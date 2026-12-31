# System Audit Walkthrough

An audit of Greenstall, a made-up shop that sells food from local farms. The product and its numbers are invented, to show the method.

## The Request

> "Every screen looks a bit different, and we want dark mode. Can you see how bad it is?"

**What we know:** one web app in React, three developers, one designer. No component library. A file with some CSS variables.

**What they have to decide:** if they can add dark mode now, or have to clean up first.

## 1. Search the Code

Counting comes before opinions. Each number has the search that found it.

| What | Found | Searched |
|---|---|---|
| Different colors in hex | 31 | `#[0-9a-f]{3,8}` in `src`, without images |
| CSS variables for color | 9, and 4 of them unused | Definitions, then uses |
| Font sizes | 11 | `font-size` |
| Different spaces | 19 | `margin`, `padding`, `gap` |
| Files that style a `<button>` | 8 | `<button` and `.btn` |
| Components with "Card" in the name | 5 | File names |

**Not searched:** the emails, and the payment page, which another company provides.

## 2. Look at the Screens

A search doesn't show what people see. We opened the five screens with most visits, at 320 and 1280px, and took a screenshot of each button, card and message.

**Buttons, grouped by what they do:**

| Job | Versions | What differs |
|---|---|---|
| Main action | 4 | Two greens, three heights |
| Second action | 3 | Border, gray fill, or only text |
| Remove | 2 | One is red, and the other looks like a normal link |

Nine looks for three jobs.

**Cards, grouped by purpose:**

| Component | Helps people | So it is |
|---|---|---|
| `ProductCard` | Choose something to open | **Card** |
| `FarmCard` | Choose something to open | **Card** |
| `RecipeCard` | Choose something to open | **Card** |
| `StatsCard` | Read a number | **Stat.** It only shares a border |
| `NoticeCard` | Learn that something happened | **Message** |

Five components with the same name, and three purposes.

## 3. What It Causes

Looking different isn't a problem by itself. These are:

| # | Finding | Severity | How we know |
|---|---|---|---|
| 1 | White text on the light green button is 2.9:1. It needs 4.5:1 | 3 | Measured |
| 2 | In `FarmCard`, the save button can't be reached with the keyboard | 4 for people who need it | Tested |
| 3 | "Remove" looks like a link in the basket, so it's easy to press by mistake | 3 | Assumed. Check with support |
| 4 | Dark mode needs changes in 31 colors, one by one | – | Counted. It answers the question |
| 5 | Three cards solve the same thing, and only one handles long names | 2 | Tested with a long name |

## 4. The Answer

**Clean the colors first, then add dark mode.** With 31 fixed colors, dark mode would be 31 separate decisions. With jobs, it's one list.

The cards can wait, except for finding 2.

## 5. The Plan

| | Do | Finished when |
|---|---|---|
| **Now** | Fix the keyboard in `FarmCard`, and the contrast of the button | Both tested again |
| **Now** | Give each color a job: 11 semantic tokens (`examples/tokens/`) | No hex colors in components. A lint rule checks it |
| **Next** | Dark theme, with the same names | Every pair is measured in both themes |
| **Next** | One Button, with three variants | The nine looks are gone |
| **Next** | One Card (`component-spec-walkthrough.md`) | The three cards are gone |
| **Later** | Sizes and spaces | New code uses only the scale |

**What we're not doing:**

- **A documentation site.** Four people can use Storybook and one page of rules
- **A component library as a package.** There's only one product
- **Renaming everything at once.** Each screen changes when someone works on it, except for colors

**Who decides:** the designer, for colors and names. A developer, for how components work. Both have half a day each week for it.

## 6. How It's Written for Agents

The team uses AI agents to write code, so the plan includes three lines in `AGENTS.md`:

```markdown
- Colors, sizes and spaces come from `src/styles/tokens.css`. Never write one directly
- Use `Card` for things people open. `ProductCard`, `FarmCard` and `RecipeCard` are old: don't copy them
- If no component fits, stop and say what's missing
```

The second line matters most. Until the old cards are gone, there are three wrong examples in the code and only one good one.

## Before and After

| Weak audit | This one |
|---|---|
| "Consistency score: 2 of 5" | "31 colors for 11 jobs" |
| "Too many button styles" | "Nine looks for three jobs" |
| "Build a design system in 12 weeks" | "Colors first, because dark mode depends on them" |
| "Will save 30% of development time" | Doesn't promise it. Counts again in three months |
