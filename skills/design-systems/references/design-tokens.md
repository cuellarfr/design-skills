# Design Tokens

How to name, write, build and change tokens. The examples are real files: `examples/tokens/`.

## Three Levels

| Level | Rule |
|---|---|
| **Core** | Lists what exists. Components never use it |
| **Semantic** | Says what it's for. This is the one people learn |
| **Component** | Only when a component has to change apart from the rest, for example for another brand |

Two levels are enough for most products. Add the third for a component that needs it, not for all of them.

**Is a semantic token well made?** Ask: if we change the brand color, does this still make sense? If someone sees only the name, will they choose the right one?

Two semantic tokens can have the same value. `color.action.default` and `color.border.focus` are both green today, but they have different jobs, and one may change.

## Names

`category.role.variant.state`

| Part | Examples |
|---|---|
| **Category** | `color`, `space`, `font`, `radius`, `duration` |
| **Role** | `background`, `text`, `border`, `action`, `feedback` |
| **Variant** | `page`, `card`, `muted`, `control`, `error` |
| **State** | `default`, `hover`, `pressed`, `disabled` |

1. **Whole words.** `background`, not `bg`
2. **Numbers for scales, words for jobs.** `space.4` is a step. `text.muted` is a decision
3. **Leave space in scales.** 1, 2, 3, 4, 6, 8 lets you add 5 later
4. **Name pairs together.** `action` needs `text.on-action`
5. **The same words in the design tool and in code**

## Format

The [Design Tokens Format Module 2025.10](https://www.designtokens.org/tr/2025.10/format/) is the first stable version. It's a report by a W3C community group, not a W3C standard, but many tools use it.

```json
{
  "color": {
    "$type": "color",
    "green": {
      "700": {
        "$value": { "colorSpace": "srgb", "components": [0.1216, 0.4196, 0.2275], "hex": "#1f6b3a" }
      }
    }
  },
  "space": {
    "$type": "dimension",
    "4": { "$value": { "value": 16, "unit": "px" } }
  },
  "duration": {
    "$type": "duration",
    "quick": { "$value": { "value": 150, "unit": "ms" } }
  }
}
```

A semantic token points to a core one:

```json
{
  "color": {
    "$type": "color",
    "action": {
      "default": { "$value": "{color.green.700}", "$description": "Links and main buttons" }
    }
  }
}
```

| Rule | Detail |
|---|---|
| **`$value` makes it a token** | Older files use `value`, without the `$` |
| **`$type`** | On the token or on a group above it |
| **Types** | `color`, `dimension`, `fontFamily`, `fontWeight`, `duration`, `cubicBezier`, `number`, `strokeStyle`, `border`, `transition`, `shadow`, `gradient`, `typography` |
| **Color** | An object with a color space and components. `hex` is an optional fallback |
| **Dimension** | A number and `px` or `rem` |
| **Duration** | A number and `ms` or `s` |
| **Names** | Can't start with `$`, or contain `.`, `{` or `}` |
| **Old tokens** | `"$deprecated": "Use color.action.default"` |
| **Files** | `.tokens` or `.tokens.json` |

**A name can't be a token and a group.** If you need `action` and `action.hover`, call the first one `action.default`.

**Check your tools first.** Not all of them read every part of this version. [Style Dictionary](https://styledictionary.com/info/dtcg/) says its support for 2025.10 isn't complete. It does build the files in `examples/tokens/`. Build one token of each type before you convert everything.

## Themes

One set of core tokens, and one semantic file for each theme with the same names:

```
core.tokens.json    every value
light.tokens.json   color.text.default → gray.900
dark.tokens.json    color.text.default → gray.50
```

The specification also has a [Resolver Module](https://www.designtokens.org/tr/2025.10/resolver/) to describe how the files combine. Use it if your tools support it.

**Dark isn't light upside down:**

- Raised surfaces get lighter. Shadows are hard to see
- Strong colors need a lighter version. In the example, green goes from 700 to 400
- Text on that lighter green has to be dark. That's why `text.on-action` exists

**Measure every pair, in every theme:**

| Pair | At least |
|---|---|
| Text on its background, including muted text and text on hover | 4.5:1 |
| Large text: 24px, or 18.5px in bold | 3:1 |
| The edge of a field, an icon, the focus outline | 3:1 |
| Lines that only separate, and disabled controls | No minimum in WCAG |

**Before:** white text on a button passes at 5.2:1, and drops to 3.7:1 on hover, because the hover color is lighter. Nobody measured it.
**After:** the button gets darker on hover: 6.5:1, then 9.5:1.

## Build

Write tokens once, and generate the rest. Never edit a generated file.

```js
// build-tokens.mjs, with Style Dictionary 5
import StyleDictionary from 'style-dictionary';

for (const theme of ['light', 'dark']) {
  const sd = new StyleDictionary({
    include: ['tokens/core.tokens.json'],
    source: [`tokens/${theme}.tokens.json`],
    platforms: {
      css: {
        transformGroup: 'css',
        buildPath: 'dist/',
        files: [{
          destination: `${theme}.css`,
          format: 'css/variables',
          filter: (token) => theme === 'light' || token.isSource, // core only once
          options: { selector: theme === 'light' ? ':root' : '[data-theme="dark"]' },
        }],
      },
    },
  });
  await sd.buildAllPlatforms();
}
```

Decide where changes start, in the design tool or in the code, and go in one direction. If both can change, they'll disagree.

A small product can keep its tokens as CSS custom properties, without a build. The names and the levels matter more than the files.

## Change or Remove a Token

1. **Find where it's used:** `grep -rn 'color-brand' src`
2. **Add the new name,** and make the old one point to it
3. **Mark the old one** with `$deprecated` and what to use now
4. **Replace the uses.** Look at each one. The same old token may have had two jobs
5. **Remove it** when the search finds nothing. In a shared system, wait for a major version

## Check

- [ ] Components use semantic tokens, with no core tokens or fixed values
- [ ] Every theme has the same names
- [ ] Each pair of colors is measured
- [ ] No token is unused, and none points to one that doesn't exist
- [ ] Someone who doesn't know the system chooses the right token from its name
