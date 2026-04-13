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

import json
import re
from pathlib import Path

from .exceptions import PaletteInputError
from .models import ColorEntry, PaletteSection, RGB
from .text import clean_single_line


HEX_PATTERN = re.compile(r"^#?[0-9a-fA-F]{6}$")
RGB_PATTERN = re.compile(r"^\s*(\d{1,3})\s*,\s*(\d{1,3})\s*,\s*(\d{1,3})\s*$")


def parse_color(value: str) -> RGB:
	"""Parse a color from hex (#RRGGBB) or RGB string (r,g,b)."""
	value = value.strip()

	if HEX_PATTERN.match(value):
		clean = value.removeprefix("#")
		return (
			int(clean[0:2], 16),
			int(clean[2:4], 16),
			int(clean[4:6], 16),
		)

	rgb_match = RGB_PATTERN.match(value)
	if rgb_match:
		rgb = tuple(int(channel) for channel in rgb_match.groups())
		if any(channel > 255 for channel in rgb):
			raise PaletteInputError("RGB values must be between 0 and 255.")
		return (rgb[0], rgb[1], rgb[2])

	raise PaletteInputError(
		"Invalid color format. Use hex like #A1B2C3 (or A1B2C3) or RGB like 161,178,195."
	)


def pick_text_color(rgb: RGB) -> RGB:
	"""Return high-contrast text color for a given RGB value."""
	r, g, b = rgb
	luminance = 0.2126 * r + 0.7152 * g + 0.0722 * b
	return (20, 20, 20) if luminance > 160 else (245, 245, 245)


def normalize_label(raw: str, rgb: RGB) -> str:
	"""Normalize user color input into display label text."""
	return f"#{raw.removeprefix('#').upper()}" if HEX_PATTERN.match(raw) else f"{rgb[0]},{rgb[1]},{rgb[2]}"


def load_sections_from_json(json_path: str) -> list[PaletteSection]:
	"""Load and validate palette sections from a JSON file."""
	path = Path(json_path)
	if not path.exists():
		raise PaletteInputError(f"JSON file not found: {json_path}")

	try:
		payload = json.loads(path.read_text(encoding="utf-8-sig"))
	except json.JSONDecodeError as exc:
		raise PaletteInputError(f"Invalid JSON: {exc}") from exc

	sections_data = payload.get("sections")
	if not isinstance(sections_data, list) or not sections_data:
		raise PaletteInputError("JSON must contain a non-empty 'sections' array.")

	sections: list[PaletteSection] = []
	for section_index, section_data in enumerate(sections_data, start=1):
		if not isinstance(section_data, dict):
			raise PaletteInputError(f"Section #{section_index} must be an object.")

		name = clean_single_line(str(section_data.get("name", "")))
		if not name:
			raise PaletteInputError(f"Section #{section_index} is missing a name.")

		colors_data = section_data.get("colors")
		if not isinstance(colors_data, list) or not colors_data:
			raise PaletteInputError(f"Section '{name}' must contain a non-empty 'colors' array.")

		section_colors: list[ColorEntry] = []
		for color_index, color_item in enumerate(colors_data, start=1):
			color_name = ""
			description = ""

			if isinstance(color_item, str):
				raw_color = color_item.strip()
			elif isinstance(color_item, dict):
				raw_color = str(color_item.get("value", "")).strip()
				color_name = clean_single_line(str(color_item.get("name", "")))
				description = clean_single_line(str(color_item.get("description", "")))
			else:
				raise PaletteInputError(f"Section '{name}' color #{color_index} must be a string or object.")

			if not raw_color:
				raise PaletteInputError(f"Section '{name}' color #{color_index} is missing 'value'.")

			try:
				rgb = parse_color(raw_color)
			except PaletteInputError as err:
				raise PaletteInputError(f"Section '{name}' color #{color_index} invalid: {err}") from err

			section_colors.append(
				ColorEntry(
					label=normalize_label(raw_color, rgb),
					rgb=rgb,
					name=color_name,
					description=description,
				)
			)

		sections.append(PaletteSection(name=name, colors=section_colors))

	return sections


__all__ = [
	"HEX_PATTERN",
	"RGB_PATTERN",
	"parse_color",
	"pick_text_color",
	"normalize_label",
	"load_sections_from_json",
]

