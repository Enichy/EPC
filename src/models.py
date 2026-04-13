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
from typing import List, Tuple


RGB = Tuple[int, int, int]


@dataclass(slots=True)
class ColorEntry:
	label: str
	rgb: RGB
	name: str = ""
	description: str = ""


@dataclass(slots=True)
class PaletteSection:
	name: str
	colors: List[ColorEntry]


@dataclass(slots=True)
class CardLayout:
	card_height: int
	description_lines: List[str]
	description_height: int
	badge_text: str
	badge_width: int


__all__ = ["RGB", "ColorEntry", "PaletteSection", "CardLayout"]

