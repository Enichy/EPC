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

from .exceptions import PaletteInputError
from .io import load_sections_from_file, print_json_error_help
from .renderer import render_palette_image
from .settings import DEFAULT_INPUT_FILE, DEFAULT_OUTPUT_FILE, DEFAULT_THEME


def generate_palette(input_file: str, output_file: str, theme: str) -> None:
	"""Generate a palette image from a JSON palette file."""
	sections = load_sections_from_file(input_file)
	if not sections:
		raise PaletteInputError("No sections/colors entered. Nothing to create.")
	render_palette_image(sections, output_file, theme=theme)


def main() -> None:
	"""Non-CLI entrypoint using project defaults (ready for GUI wrapping)."""
	print("=== Palette Creator ===")
	try:
		generate_palette(DEFAULT_INPUT_FILE, DEFAULT_OUTPUT_FILE, DEFAULT_THEME)
	except PaletteInputError as err:
		print_json_error_help(err)
		return

	print(f"Palette image created: {DEFAULT_OUTPUT_FILE}")


__all__ = ["generate_palette", "main"]
