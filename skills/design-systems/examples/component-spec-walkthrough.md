# Component Spec Walkthrough

How the made-up Greenstall team replaced three cards with one, from the question to the finished spec. The component works: open `card.html`.

## 1. Do We Need One Component, or Three?

| Today | Purpose | Behavior |
|---|---|---|
| `ProductCard` | Choose something to open | Opens the product. Has "Save" |
| `FarmCard` | Choose something to open | Opens the farm. Has "Save" |
| `RecipeCard` | Choose something to open | Opens the recipe |

Same purpose, same behavior: one component. The missing "Save" on recipes isn't a different purpose. It's an optional part.

**Purpose:** helps people choose one thing to open from a group.

## 2. What the Parts Are

| Part | Required | Decision |
|---|---|---|
| **Title** | Yes | It's the link |
| **Image** | No | Decorative. The title already says what it is, so `alt=""` |
| **Details** | No | One or two short lines |
| **Action** | No | One place for one button. For more, open the page |

**What we said no to:**

- **A "Read more" button.** The title is already the link. Ten "Read more" links in a list don't say where they go
- **A `type="product"` option.** The card doesn't need to know what's inside
- **A horizontal variant.** Only one screen wanted it. We'll look again if a second one does

## 3. The Difficult Parts

**How can people press anywhere, and still have a button?**

| Option | Problem |
|---|---|
| Put everything inside a link | A button inside a link isn't valid |
| Listen for clicks on the card with JavaScript | Opening in a new tab and right click stop working |
| **Make the title's link cover the card** | Selecting text with a mouse is difficult. We accept it |

**What happens when it's sold out?** The first idea was to fade the card and disable it. But people still want to open it, to see when it's back. So it stays normal, and says "Sold out · Back in May".

**Long titles?** They wrap. We tried cutting them at two lines, and "Mixed box of seasonal vegetables…" was the same for three products.

**What do screen readers say first?** In the HTML, the title comes before the image, so people hear what the card is about. CSS puts the image on top. This is safe because the image has no controls and says nothing.

## 4. The Spec

### Card

**Helps people** choose one thing to open from a group. **Looked after by** the designer.

**Use it for** products, farms and recipes in a list.
**Don't use it for** a number (Stat), something that happened (Message) or a form.

| Part | Required | Content |
|---|---|---|
| Title | Yes | Wraps. Never cut |
| Image | No | 3:2, cropped from the center. `alt=""` |
| Details | No | Wrap |
| Action | No | One button |

| State | What changes |
|---|---|
| Default | |
| Hover | The border turns green, and the title is underlined |
| Focus on the link | An outline around the whole card |
| Focus on the action | An outline around the button |
| Not available | The first detail says it: "Sold out". It still opens |

Loading and empty belong to the list, not to the card.

**Access**

| | |
|---|---|
| HTML | An `<article>` in a list item, with a heading at the level the page needs |
| Keys | `Tab` to the link, then to the action. `Enter` opens |
| Name of the action | Includes the title: "Save Tomatoes" |
| Saved or not | `aria-pressed`. The name doesn't change |
| Contrast | Muted text: 6.4:1 in light, 5.8:1 in dark |
| Target | The button is 44px high |
| Less motion | The border changes without animation |

**Sizes:** it fills its space. The list decides how many fit, with at least 260px for each.

**Tokens**

| Part | Token |
|---|---|
| Background, border | `color.background.card`, `color.border.divider` |
| Border on hover | `color.action.default` |
| Focus | `color.border.focus` |
| Title, details | `color.text.default`, `color.text.muted` |
| Inner space, gaps | `space.4`, `space.2` |
| Corners | `radius.card`, and `radius.control` for the image |

**Made of:** Button. **Used in:** home, search, farm page, saved items.

## 5. How It Was Tested

| Check | Result |
|---|---|
| Automated check (axe), light and dark, 320 and 1000px | No problems found |
| Keyboard | Link, then action, in each card. No extra stops |
| Press on the text and the image | Opens it |
| Press on "Save" | Saves, and doesn't open it |
| Long title, no image, 320px | Nothing is cut or overflows |
| Screen reader | **Not tested yet** |
| Right-to-left languages | Not tested. The product doesn't have them |

## 6. What Happened to the Old Ones

1. The new Card went into search first, where the three old ones appeared together
2. The old files got a comment: `Old. Use Card`, and `AGENTS.md` says the same
3. Each screen changed when someone worked on it
4. When the search for `ProductCard`, `FarmCard` and `RecipeCard` found nothing, they were deleted
