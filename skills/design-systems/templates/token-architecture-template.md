# Tokens: [System]

**Looked after by:** [Name] · **Updated:** [Date]
**Start of every change:** [The code / the design tool]. The other one follows

## Names

`category.role.variant.state`

**Words we use:** [background, text, border, action, feedback]
**Words we don't use:** [Color names in semantic tokens, abbreviations]

## Core

Every value there is. Components never use these.

| Group | Values |
|---|---|
| `color.[green]` | [300, 400, 700, 800] |
| `color.gray` | [0, 50, 200, 400, 500, 600, 800, 900] |
| `space` | [1: 4px, 2: 8px, 3: 12px, 4: 16px, 6: 24px, 8: 32px] |
| `radius` | [control: 4px, card: 8px] |
| `font.size` | [small: 0.875rem, body: 1rem, title: 1.25rem] |
| `duration` | [quick: 150ms] |

## Semantic Colors

| Token | For | Never for | Light | Dark |
|---|---|---|---|---|
| `color.background.page` | Behind everything | | | |
| `color.background.card` | | | | |
| `color.text.default` | | | | |
| `color.text.muted` | | | | |
| `color.text.on-action` | Text on an action color | | | |
| `color.action.default` | What people can press | Decoration | | |
| `color.action.hover` | | | | |
| `color.border.divider` | Lines between things | The edge of a field | | |
| `color.border.control` | The edge of fields and buttons | | | |
| `color.border.focus` | | | | |
| `color.feedback.error` | | | | |

Add `success`, `warning` or `info` when a screen needs them.

## Contrast

| Text or edge | On | Needs | Light | Dark |
|---|---|---|---|---|
| `text.default` | `background.page`, `background.card` | 4.5:1 | | |
| `text.muted` | `background.page`, `background.card` | 4.5:1 | | |
| `text.on-action` | `action.default`, `action.hover` | 4.5:1 | | |
| `action.default` as a link | `background.page`, `background.card` | 4.5:1 | | |
| `feedback.error` | `background.page`, `background.card` | 4.5:1 | | |
| `border.control` | `background.page`, `background.card` | 3:1 | | |
| `border.focus` | `background.page`, `background.card` | 3:1 | | |

## Text Styles

| Style | Size | Weight | Line height | For |
|---|---|---|---|---|
| `title` | | | | |
| `body` | | | | |
| `small` | | | | |

## Component Tokens

Only the ones that a semantic token can't solve.

| Token | Points to | Why it's needed |
|---|---|---|
| | | |

## Build

| Goes to | Format | Made with |
|---|---|---|
| Web | [CSS custom properties] | |
| [iOS, Android, design tool] | | |

**Generated files, never edited by hand:** [Paths]

## Old Tokens

| Old | Use now | Remove on |
|---|---|---|
| | | |
