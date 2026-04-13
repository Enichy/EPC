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

from .parsing import load_sections_from_json
from .settings import JSON_FORMAT_EXAMPLE


def load_sections_from_file(input_file: str) -> list:
	"""Load sections from a JSON file path."""
	return load_sections_from_json(input_file)


def print_json_error_help(error: Exception) -> None:
	"""Print a validation error and an example JSON payload."""
	print(f"Error: {error}")
	print("\nJSON format example:")
	print(JSON_FORMAT_EXAMPLE)


__all__ = ["load_sections_from_file", "print_json_error_help"]

