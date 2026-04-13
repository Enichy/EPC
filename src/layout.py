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

from PIL import ImageDraw, ImageFont

from .models import CardLayout, ColorEntry, PaletteSection
from .settings import RenderSettings
from .typography import line_height, multiline_height, wrap_lines


def measure_card_layout(
	color: ColorEntry,
	draw: ImageDraw.ImageDraw,
	settings: RenderSettings,
	name_font: ImageFont.ImageFont,
	body_font: ImageFont.ImageFont,
	meta_font: ImageFont.ImageFont,
) -> CardLayout:
	"""Measure dynamic card metrics from text content and typography settings."""
	description_max_width = settings.card_width - settings.card_padding * 2
	description_lines = wrap_lines(color.description, description_max_width, draw, body_font)
	description_height = multiline_height(len(description_lines), body_font, settings.description_gap) if description_lines else 0
	name_height = line_height(name_font, 8)
	rgb_height = line_height(meta_font, 0) + 10
	text_top = settings.card_padding + settings.swatch_height + 18
	badge_text = f"RGB {color.rgb[0]}, {color.rgb[1]}, {color.rgb[2]}"
	badge_width = 18 + int(draw.textlength(badge_text, font=meta_font)) + 18
	content_bottom = text_top + name_height + 12 + description_height + 14 + rgb_height
	card_height = max(content_bottom + settings.card_padding, settings.card_padding * 2 + settings.swatch_height + 18 + name_height + 24)
	return CardLayout(
		card_height=card_height,
		description_lines=description_lines,
		description_height=description_height,
		badge_text=badge_text,
		badge_width=badge_width,
	)


def build_card_layouts(
	sections: List[PaletteSection],
	draw: ImageDraw.ImageDraw,
	settings: RenderSettings,
	name_font: ImageFont.ImageFont,
	body_font: ImageFont.ImageFont,
	meta_font: ImageFont.ImageFont,
) -> List[List[List[CardLayout]]]:
	"""Build row-wise card layout metadata for all sections."""
	card_layouts: List[List[List[CardLayout]]] = []
	for section in sections:
		section_rows: List[List[CardLayout]] = []
		for row_start in range(0, len(section.colors), settings.cards_per_row):
			row_cards = section.colors[row_start : row_start + settings.cards_per_row]
			row_layouts = [
				measure_card_layout(color, draw, settings, name_font, body_font, meta_font)
				for color in row_cards
			]
			section_rows.append(row_layouts)
		card_layouts.append(section_rows)
	return card_layouts


def section_height(section_index: int, card_layouts: List[List[List[CardLayout]]], settings: RenderSettings) -> int:
	"""Compute full vertical section height including rows and gaps."""
	rows = card_layouts[section_index]
	rows_height = 0
	for row_layouts in rows:
		rows_height += max(layout.card_height for layout in row_layouts)
	rows_height += settings.card_gap * max(len(rows) - 1, 0)
	return settings.section_header_height + rows_height + settings.section_gap


__all__ = ["measure_card_layout", "build_card_layouts", "section_height"]

