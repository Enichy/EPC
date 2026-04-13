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
from .text import clean_single_line


def load_font(size: int, bold: bool = False) -> ImageFont.ImageFont:
	"""Load a preferred system font with fallback to PIL default font."""
	font_candidates = [
		"segoeuivariable.ttf" if not bold else "segoeuib.ttf",
		"segoeui.ttf",
		"aptos.ttf" if not bold else "aptosbd.ttf",
		"calibri.ttf" if not bold else "calibrib.ttf",
		"arial.ttf" if not bold else "arialbd.ttf",
	]
	for candidate in font_candidates:
		try:
			return ImageFont.truetype(candidate, size=size)
		except OSError:
			continue
	return ImageFont.load_default()


def line_height(font: ImageFont.ImageFont, line_gap: int = 4) -> int:
	"""Compute effective line height including gap."""
	bbox = font.getbbox("Ag")
	return (bbox[3] - bbox[1]) + line_gap


def wrap_text(text: str, max_width: int, draw: ImageDraw.ImageDraw, font: ImageFont.ImageFont) -> List[str]:
	"""Word-wrap text to a maximum rendered width."""
	words = clean_single_line(text).split()
	if not words:
		return []

	lines: List[str] = []
	current = words[0]
	for word in words[1:]:
		candidate = f"{current} {word}"
		if draw.textlength(candidate, font=font) <= max_width:
			current = candidate
		else:
			lines.append(current)
			current = word
	lines.append(current)
	return lines


def wrap_lines(text: str, max_width: int, draw: ImageDraw.ImageDraw, font: ImageFont.ImageFont) -> List[str]:
	"""Compatibility wrapper around wrap_text."""
	return wrap_text(text, max_width, draw, font)


def multiline_height(lines: int, font: ImageFont.ImageFont, gap: int) -> int:
	"""Return the rendered block height for a given line count."""
	if lines <= 0:
		return 0
	return line_height(font, gap) * lines - gap


def text_height_for_lines(count: int, font: ImageFont.ImageFont, line_gap: int) -> int:
	"""Convenience helper equivalent to multiline_height."""
	return multiline_height(count, font, line_gap)


def ellipsize(text: str, max_width: int, draw: ImageDraw.ImageDraw, font: ImageFont.ImageFont) -> str:
	"""Trim text and append ellipsis to fit max width."""
	clean = clean_single_line(text)
	if not clean:
		return ""
	if draw.textlength(clean, font=font) <= max_width:
		return clean
	trimmed = clean
	while trimmed and draw.textlength(f"{trimmed}...", font=font) > max_width:
		trimmed = trimmed[:-1]
	return f"{trimmed}..." if trimmed else "..."


def fit_text_lines(
	text: str,
	max_width: int,
	max_height: int,
	draw: ImageDraw.ImageDraw,
	font: ImageFont.ImageFont,
	line_gap: int,
) -> List[str]:
	"""Fit wrapped text into a max rendered height, truncating with ellipsis if needed."""
	lines = wrap_lines(text, max_width, draw, font)
	if not lines:
		return []

	result: List[str] = []
	for line in lines:
		candidate = result + [line]
		if multiline_height(len(candidate), font, line_gap) <= max_height:
			result = candidate
		else:
			if result:
				last = result[-1]
				while last and draw.textlength(f"{last}…", font=font) > max_width:
					last = last[:-1]
				result[-1] = f"{last}…" if last else "…"
			else:
				result = [ellipsize(line, max_width, draw, font)]
			break

	while result and multiline_height(len(result), font, line_gap) > max_height:
		result.pop()
		if result:
			result[-1] = ellipsize(result[-1], max_width, draw, font)

	return result


__all__ = [
	"load_font",
	"line_height",
	"wrap_text",
	"wrap_lines",
	"multiline_height",
	"text_height_for_lines",
	"ellipsize",
	"fit_text_lines",
]

