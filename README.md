# Semantic contrast tokens

Seven semantic roles per theme, with a compiled CSS file, a Tailwind CSS v4 theme mapping and measured contrast ratios. Copy `tokens.css` into a stylesheet. Set `data-theme="dark"` on the root element for the dark palette.

```css
@import "tailwindcss";
@import "./tokens.css";
@import "./tailwind-v4.css";
```

Use `bg-surface text-text` for body copy and `bg-action text-on-action` for a button. The focus token was measured against the surface. Put a surface-colored gap between the button and the focus ring when using that pair. Recheck any other background, overlay or opacity in the final UI.

Run `python build.py` after changing the JSON, then `python build.py --check` to reproduce the CSS and the ten measurements. Relative luminance uses the sRGB transfer function. Text pairs use a minimum of 4.5 and boundary and focus pairs use 3. Compare unrounded ratios with the thresholds. Keyboard operation, indicator geometry, large text variants and state communication require their own checks. [W3C contrast guidance](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)

Inspect the same hex values in the [Color Harmony Guide brand contrast matrix](https://colorharmonyguide.com/resources/practical-guides/wcag-text-contrast-matrix-for-multiple-brand-colors.html). MIT licensed.
