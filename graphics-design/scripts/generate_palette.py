#!/usr/bin/env python3
"""
Generate harmonious color palettes from a base hex color.

Usage:
    python3 generate_palette.py #3B82F6
    python3 generate_palette.py 3B82F6 --scheme complementary
"""

import colorsys
import argparse
import sys

def hex_to_rgb(hex_color):
    hex_color = hex_color.lstrip('#')
    if len(hex_color) != 6:
        raise ValueError("Hex color must be 6 characters")
    return tuple(int(hex_color[i:i+2], 16) / 255.0 for i in (0, 2, 4))

def rgb_to_hex(rgb):
    return '#{:02x}{:02x}{:02x}'.format(
        int(rgb[0] * 255),
        int(rgb[1] * 255),
        int(rgb[2] * 255)
    )

def generate_palette(base_hex, scheme="analogous"):
    r, g, b = hex_to_rgb(base_hex)
    h, l, s = colorsys.rgb_to_hls(r, g, b)
    
    colors = {"base": base_hex.upper()}
    
    if scheme == "complementary":
        h2 = (h + 0.5) % 1.0
        colors["complement"] = rgb_to_hex(colorsys.hls_to_rgb(h2, l, s))
    elif scheme == "analogous":
        for i, offset in enumerate([-0.083, 0.083], 1):  # ~30 degrees
            h_new = (h + offset) % 1.0
            colors[f"analogous_{i}"] = rgb_to_hex(colorsys.hls_to_rgb(h_new, l, s))
    elif scheme == "triadic":
        for i, offset in enumerate([1/3, 2/3], 1):
            h_new = (h + offset) % 1.0
            colors[f"triadic_{i}"] = rgb_to_hex(colorsys.hls_to_rgb(h_new, l, s))
    elif scheme == "split-complementary":
        for i, offset in enumerate([0.5 - 0.083, 0.5 + 0.083], 1):
            h_new = (h + offset) % 1.0
            colors[f"split_{i}"] = rgb_to_hex(colorsys.hls_to_rgb(h_new, l, s))
    else:
        # monochromatic variations
        for i, lightness in enumerate([max(0.1, l - 0.3), min(0.9, l + 0.2), min(0.95, l + 0.4)], 1):
            colors[f"mono_{i}"] = rgb_to_hex(colorsys.hls_to_rgb(h, lightness, s))
    
    # Always add some neutrals
    colors["neutral_dark"] = "#1F2937"
    colors["neutral_mid"] = "#6B7280"
    colors["neutral_light"] = "#F3F4F6"
    
    return colors

def main():
    parser = argparse.ArgumentParser(description="Generate color palettes")
    parser.add_argument("hex", help="Base hex color (with or without #)")
    parser.add_argument("--scheme", default="analogous",
                        choices=["analogous", "complementary", "triadic", "split-complementary", "monochromatic"],
                        help="Harmony scheme")
    args = parser.parse_args()
    
    try:
        palette = generate_palette(args.hex, args.scheme)
        print(f"\nPalette ({args.scheme}) based on {args.hex.upper()}:\n")
        for name, hex_val in palette.items():
            print(f"  {name:20} {hex_val}")
        print("\nTip: Verify contrast ratios against intended backgrounds.")
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
