"""colortool —— 零依赖的颜色换算与对比度命令行工具。

::

    from colortool import parse_color, rgb_to_hsl, contrast_ratio

    rgb = parse_color("#ff8800")
"""

from colortool.core.color import (NAMED_COLORS, best_text_color,
                                  contrast_ratio, darken, lighten,
                                  parse_color, relative_luminance, rgb_to_hex,
                                  rgb_to_hsl, hsl_to_rgb)

__version__ = "1.0.0"

__all__ = ["parse_color", "rgb_to_hex", "rgb_to_hsl", "hsl_to_rgb",
           "relative_luminance", "contrast_ratio", "best_text_color",
           "lighten", "darken", "NAMED_COLORS", "__version__"]
