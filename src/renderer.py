#        ______     __   __     __     ______     __  __     __  __    
#       /\  ___\   /\ "-.\ \   /\ \   /\  ___\   /\ \_\ \   /\ \_\ \   
#       \ \  __\   \ \ \-.  \  \ \ \  \ \ \____  \ \  __ \  \ \____ \  
#        \ \_____\  \ \_\\"\_\  \ \_\  \ \_____\  \ \_\ \_\  \/\_____\ 
#         \/_____/   \/_/ \/_/   \/_/   \/_____/   \/_/\/_/   \/_____/ 
#                                                                      
#
# This file is part of Eni's Palette Creator.
# Copyright (c) 2026 Enichy. All rights reserved.


from __future__ import annotations

from typing import List

from PIL import Image, ImageDraw

from .layout import build_card_layouts, section_height
from .models import CardLayout, ColorEntry, PaletteSection
from .settings import RenderSettings
from .themes import ThemeTokens, get_theme_tokens
from .typography import ellipsize, fit_text_lines, line_height, load_font, text_height_for_lines


class PaletteRenderer:
	"""Stateful renderer that draws a full palette image from sections."""
	def __init__(self, theme: str, settings: RenderSettings | None = None) -> None:
		self.settings = settings or RenderSettings()
		self.tokens: ThemeTokens = get_theme_tokens(theme)
		self.header_font = load_font(self.settings.header_font_size, bold=True)
		self.section_font = load_font(self.settings.section_font_size, bold=True)
		self.name_font = load_font(self.settings.name_font_size, bold=True)
		self.body_font = load_font(self.settings.body_font_size)
		self.meta_font = load_font(self.settings.meta_font_size, bold=True)

	def render(self, sections: List[PaletteSection], output_file: str) -> None:
		"""Render the provided sections to an output image path."""
		image_width = (
			self.settings.outer_padding * 2
			+ self.settings.cards_per_row * self.settings.card_width
			+ (self.settings.cards_per_row - 1) * self.settings.card_gap
		)
		probe = Image.new("RGBA", (10, 10), (0, 0, 0, 0))
		probe_draw = ImageDraw.Draw(probe, "RGBA")
		card_layouts = build_card_layouts(
			sections,
			probe_draw,
			self.settings,
			self.name_font,
			self.body_font,
			self.meta_font,
		)
		image_height = (
			self.settings.outer_padding * 2
			+ 96
			+ sum(section_height(i, card_layouts, self.settings) for i in range(len(sections)))
		)
		image = Image.new("RGBA", (image_width, image_height), color=self.tokens.background)
		draw = ImageDraw.Draw(image, "RGBA")

		self._draw_panel(draw, image_width, image_height)
		self._draw_header(draw)
		y = self.settings.outer_padding + self.settings.header_to_sections_y
		for section_index, section in enumerate(sections):
			y = self._draw_section(draw, section.name, y, image_width)
			y = self._draw_section_rows(draw, section, card_layouts[section_index], y)
			y += self.settings.section_gap

		image.convert("RGB").save(output_file)

	def _draw_panel(self, draw: ImageDraw.ImageDraw, image_width: int, image_height: int) -> None:
		pad = self.settings.outer_padding
		draw.rounded_rectangle(
			[pad - 8, pad - 8, image_width - pad + 8, image_height - pad + 8],
			radius=self.tokens.outer_radius,
			fill=self.tokens.panel_fill,
			outline=self.tokens.panel_outline,
			width=2,
		)

	def _draw_header(self, draw: ImageDraw.ImageDraw) -> None:
		pad = self.settings.outer_padding
		header_bbox = draw.textbbox((0, 0), self.settings.header_title, font=self.header_font)
		header_text_w = header_bbox[2] - header_bbox[0]
		header_y = pad
		draw.text((pad + 8, header_y), self.settings.header_title, fill=self.tokens.header_text, font=self.header_font)
		gold_line_x = pad + 8 + header_text_w + 14
		draw.rectangle(
			[
				gold_line_x,
				header_y + self.settings.header_gold_line_y_offset,
				gold_line_x + self.settings.header_gold_line_width,
				header_y + self.settings.header_gold_line_y_offset + self.settings.header_gold_line_height,
			],
			fill=self.tokens.accent,
		)

	def _draw_section(self, draw: ImageDraw.ImageDraw, section_name: str, y: int, image_width: int) -> int:
		section_bar_top = y
		section_bar_bottom = y + self.settings.section_bar_height
		section_bbox = draw.textbbox((0, 0), section_name, font=self.section_font)
		section_text_h = section_bbox[3] - section_bbox[1]
		section_text_y = (
			section_bar_top
			+ ((section_bar_bottom - section_bar_top) - section_text_h) // 2
			- section_bbox[1]
			+ self.settings.section_text_nudge_y
		)
		draw.rounded_rectangle(
			[
				self.settings.outer_padding + 6,
				section_bar_top,
				image_width - self.settings.outer_padding - 6,
				section_bar_bottom,
			],
			radius=10,
			fill=self.tokens.section_bar_fill,
		)
		draw.text((self.settings.outer_padding + 18, section_text_y), section_name, fill=self.tokens.section_text, font=self.section_font)
		return y + self.settings.section_header_height

	def _draw_section_rows(
		self,
		draw: ImageDraw.ImageDraw,
		section: PaletteSection,
		section_row_layouts: List[List[CardLayout]],
		y: int,
	) -> int:
		for row_index, row_layouts in enumerate(section_row_layouts):
			row_height = max(layout.card_height for layout in row_layouts)
			row_y = y
			row_colors = section.colors[row_index * self.settings.cards_per_row : row_index * self.settings.cards_per_row + len(row_layouts)]
			for col_index, (color, layout) in enumerate(zip(row_colors, row_layouts)):
				x = self.settings.outer_padding + col_index * (self.settings.card_width + self.settings.card_gap)
				self._draw_card(draw, x, row_y, row_height, color, layout)
			y += row_height + self.settings.card_gap
		return y

	def _draw_card(
		self,
		draw: ImageDraw.ImageDraw,
		x: int,
		card_y: int,
		row_height: int,
		color: ColorEntry,
		layout: CardLayout,
	) -> None:
		self._draw_soft_shadow(draw, x, card_y, x + self.settings.card_width, card_y + row_height, radius=16)
		draw.rounded_rectangle(
			[x, card_y, x + self.settings.card_width, card_y + row_height],
			radius=16,
			fill=self.tokens.card_fill,
			outline=self.tokens.card_outline,
			width=1,
		)

		swatch_x0 = x + self.settings.card_padding
		swatch_y0 = card_y + self.settings.card_padding
		swatch_x1 = x + self.settings.card_width - self.settings.card_padding
		swatch_y1 = swatch_y0 + self.settings.swatch_height
		draw.rounded_rectangle([swatch_x0, swatch_y0, swatch_x1, swatch_y1], radius=12, fill=color.rgb + (255,))

		self._draw_color_badge(draw, swatch_x0, swatch_y0, swatch_x1, swatch_y1, color.label, color.rgb, layout)

		text_x = x + self.settings.card_padding
		name_y = swatch_y1 + 18
		name_fill = (245, 247, 251, 255) if self.tokens.card_fill[0] < 200 else (34, 40, 51, 255)
		name_text = ellipsize(color.name or "Unnamed Color", self.settings.card_width - self.settings.card_padding * 2, draw, self.name_font)
		draw.text((text_x, name_y), name_text, fill=name_fill, font=self.name_font)

		desc_text = color.description or ""
		desc_start_y = name_y + line_height(self.name_font, 8) + 8
		rgb_badge_h = 26
		max_desc_height = max(0, row_height - (desc_start_y - card_y) - rgb_badge_h - 22)
		if desc_text:
			wrap_width = self.settings.card_width - self.settings.card_padding * 2
			desc_lines = fit_text_lines(desc_text, wrap_width, max_desc_height, draw, self.body_font, 6)
			for line_index, line in enumerate(desc_lines):
				draw.text((text_x, desc_start_y + line_index * line_height(self.body_font, 6)), line, fill=self.tokens.body_text, font=self.body_font)
			rgb_y = desc_start_y + text_height_for_lines(len(desc_lines), self.body_font, 6) + 14
		else:
			rgb_y = desc_start_y + 6

		self._draw_rgb_badge(draw, text_x, rgb_y, row_height, card_y, color.rgb)

	def _draw_color_badge(
		self,
		draw: ImageDraw.ImageDraw,
		swatch_x0: int,
		swatch_y0: int,
		swatch_x1: int,
		swatch_y1: int,
		overlay_text: str,
		rgb: tuple[int, int, int],
		layout: CardLayout,
	) -> None:
		badge_margin = 14
		badge_h = 28
		badge_w = min(layout.badge_width + 10, swatch_x1 - swatch_x0 - 2 * badge_margin)
		badge_x1 = swatch_x1 - badge_margin
		badge_x0 = badge_x1 - badge_w
		badge_y1 = swatch_y1 - badge_margin
		badge_y0 = badge_y1 - badge_h
		badge_fill = (255, 255, 255, 210) if sum(rgb) < 420 else (18, 20, 26, 155)
		badge_text_fill = (18, 20, 26, 255) if badge_fill[0] > 200 else (255, 255, 255, 255)
		draw.rounded_rectangle(
			[badge_x0, badge_y0, badge_x1, badge_y1],
			radius=badge_h // 2,
			fill=badge_fill,
			outline=(255, 255, 255, 150) if badge_fill[0] < 200 else (255, 255, 255, 220),
			width=1,
		)
		draw.text((badge_x0 + 10, badge_y0 + 5), overlay_text, fill=badge_text_fill, font=self.meta_font)

	def _draw_rgb_badge(self, draw: ImageDraw.ImageDraw, text_x: int, rgb_y: int, row_height: int, card_y: int, rgb: tuple[int, int, int]) -> None:
		rgb_badge_h = 26
		rgb_label = f"RGB {rgb[0]}, {rgb[1]}, {rgb[2]}"
		rgb_badge_w = int(draw.textlength(rgb_label, font=self.meta_font)) + 28
		rgb_badge_y1 = min(rgb_y + rgb_badge_h, card_y + row_height - 14)
		rgb_badge_y0 = rgb_badge_y1 - rgb_badge_h
		rgb_badge_x0 = text_x
		rgb_badge_x1 = rgb_badge_x0 + rgb_badge_w
		draw.rounded_rectangle(
			[rgb_badge_x0, rgb_badge_y0, rgb_badge_x1, rgb_badge_y1],
			radius=rgb_badge_h // 2,
			fill=(241, 244, 249, 255) if self.tokens.card_fill[0] > 200 else (41, 45, 55, 255),
			outline=(219, 225, 236, 255) if self.tokens.card_fill[0] > 200 else (71, 77, 90, 255),
			width=1,
		)
		draw.text(
			(rgb_badge_x0 + 14, rgb_badge_y0 + 5),
			rgb_label,
			fill=(96, 107, 124, 255) if self.tokens.card_fill[0] > 200 else (220, 226, 236, 255),
			font=self.meta_font,
		)

	@staticmethod
	def _draw_soft_shadow(draw: ImageDraw.ImageDraw, x0: int, y0: int, x1: int, y1: int, radius: int) -> None:
		for i, alpha in enumerate((18, 10, 5), start=1):
			shade = (0, 0, 0, alpha)
			draw.rounded_rectangle([x0 + i, y0 + i, x1 + i, y1 + i], radius=radius, fill=shade)


def render_palette_image(sections: List[PaletteSection], output_file: str, theme: str = "editorial") -> None:
	"""Functional rendering entrypoint used by the CLI."""
	renderer = PaletteRenderer(theme=theme)
	renderer.render(sections, output_file)


__all__ = ["PaletteRenderer", "render_palette_image"]

