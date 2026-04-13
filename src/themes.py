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


@dataclass(frozen=True, slots=True)
class ThemeTokens:
	"""Visual token set used by the palette renderer."""
	background: tuple[int, int, int, int]
	panel_fill: tuple[int, int, int, int]
	panel_outline: tuple[int, int, int, int]
	header_fill: tuple[int, int, int, int]
	section_bar_fill: tuple[int, int, int, int]
	section_text: tuple[int, int, int, int]
	card_fill: tuple[int, int, int, int]
	card_outline: tuple[int, int, int, int]
	body_text: tuple[int, int, int, int]
	meta_text: tuple[int, int, int, int]
	header_text: tuple[int, int, int, int]
	accent: tuple[int, int, int, int]
	shadow_tones: tuple[int, int, int]
	outer_radius: int


def get_theme_tokens(theme: str) -> ThemeTokens:
	"""Return theme tokens for a named theme, defaulting to light."""
	default_theme = ThemeTokens(
		background=(238, 242, 248, 255),
		panel_fill=(250, 251, 254, 255),
		panel_outline=(222, 228, 238, 255),
		header_fill=(229, 236, 246, 255),
		section_bar_fill=(229, 236, 246, 255),
		section_text=(36, 47, 63, 255),
		card_fill=(255, 255, 255, 255),
		card_outline=(218, 224, 235, 255),
		body_text=(92, 102, 117, 255),
		meta_text=(96, 107, 124, 255),
		header_text=(25, 31, 40, 255),
		accent=(187, 153, 87, 255),
		shadow_tones=(18, 10, 5),
		outer_radius=20,
	)
	if theme == "editorial":
		return ThemeTokens(
			background=(18, 20, 26, 255),
			panel_fill=(24, 26, 33, 255),
			panel_outline=(56, 61, 71, 255),
			header_fill=(31, 34, 43, 255),
			section_bar_fill=(37, 41, 51, 255),
			section_text=(239, 242, 247, 255),
			card_fill=(28, 31, 39, 255),
			card_outline=(63, 69, 81, 255),
			body_text=(196, 204, 218, 255),
			meta_text=(154, 166, 183, 255),
			header_text=(245, 246, 249, 255),
			accent=(192, 159, 95, 255),
			shadow_tones=(0, 0, 0),
			outer_radius=24,
		)
	return default_theme


__all__ = ["ThemeTokens", "get_theme_tokens"]

