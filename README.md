# dotcolors

A tiny Python library for accessing standard CSS colors via dot notation, bracket lookup, or reverse hex lookup. Supports 140+ colors. All colors are inherited from the W3C CSS color specification.

## Installation

```bash
pip install dotcolors
```

## Usage

Import the colors:
`from dotcolors import colors`

To get a color from the color dictionary using dot notation:
`cornflowerblue = colors.cornflowerblue`

Using a key lookup:
`rebeccapurple = colors["rebeccapurple"]`

You can also get the name of a color from its hex code:
`color_name = colors["#da70d6"]`
