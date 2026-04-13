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

from dataclasses import dataclass


OUTPUT_IMAGE_EXTENSIONS = (".png", ".jpg", ".jpeg", ".webp")
DEFAULT_INPUT_FILE = "palette.json"
DEFAULT_OUTPUT_FILE = "palette.png"
DEFAULT_THEME = "editorial"

JSON_FORMAT_EXAMPLE = (
	'{\n'
	'  "sections": [\n'
	'    {"name": "Primary", "colors": [\n'
	'      {"value": "#112233", "name": "Deep Navy", "description": "Main brand anchor"},\n'
	'      {"value": "#445566", "name": "Storm", "description": "Support tone"},\n'
	'      "12,34,56"\n'
	'    ]},\n'
	'    {"name": "Metal", "colors": [\n'
	'      {"value": "#B0B0B0", "name": "Steel", "description": "Cool metallic"},\n'
	'      {"value": "#D4AF37", "name": "Gold", "description": "Accent metallic"}\n'
	'    ]}\n'
	'  ]\n'
	'}'
)


@dataclass(frozen=True, slots=True)
class RenderSettings:
	cards_per_row: int = 4
	card_width: int = 330
	swatch_height: int = 160
	outer_padding: int = 44
	section_header_height: int = 58
	section_gap: int = 28
	card_gap: int = 18
	card_padding: int = 16
	description_gap: int = 7
	header_font_size: int = 40
	section_font_size: int = 26
	name_font_size: int = 21
	body_font_size: int = 18
	meta_font_size: int = 14
	header_title: str = "Custom Palette"
	header_gold_line_width: int = 80
	header_gold_line_y_offset: int = 29
	header_gold_line_height: int = 2
	header_to_sections_y: int = 64
	section_bar_height: int = 48
	section_text_nudge_y: int = 4


__all__ = [
	"OUTPUT_IMAGE_EXTENSIONS",
	"DEFAULT_INPUT_FILE",
	"DEFAULT_OUTPUT_FILE",
	"DEFAULT_THEME",
	"JSON_FORMAT_EXAMPLE",
	"RenderSettings",
]

