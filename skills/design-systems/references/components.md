# Components

How to specify a component so different people build and use the same one.

## Spec

Use `templates/component-spec-template.md`. Write it while you build. That's when the questions appear.

**Write the purpose first.** If you can't say it in a sentence, you may have two components, or none.

| Weak | Strong |
|---|---|
| "A flexible container for content" | "Helps people choose one thing to open from a group" |
| "Use when appropriate" | "Use for things people open. For a number, use Stat" |
| "Supports long titles" | "Titles wrap. They're never cut, because the end is often what's different" |

## Parts and Variants

- **List the parts,** and say which are required. Everything optional is a case to test
- **Let people put things in places** instead of adding options. One "action" place is simpler than `showButton`, `buttonLabel` and `buttonIcon`
- **A variant needs a reason to choose it,** not only a look. "Compact: in lists of more than 20" is a reason
- **Don't let options fight.** If `loading` and `disabled` can both be on, say what happens
- **Watch how people get around it.** Styles added from outside show what's missing

## States

Only specify the ones the component can have. A card isn't "disabled" if you can still open it.

| Kind | States |
|---|---|
| **From the person** | Default, hover, focus, pressed |
| **From a choice** | Off, on, mixed, selected |
| **From the data** | Loading, empty, wrong, read-only, not available |

- **Say who shows it.** An empty list is a message from the list, not from each card
- **Focus and hover aren't the same.** Many people never see hover
- **Paler isn't enough.** "Sold out" needs words. Fading a whole component also lowers the contrast of its text

## Content

Give the real limits, and what happens after them:

| Question | Decide |
|---|---|
| The longest text? | Wrap first. Cut only if people can see the rest without a mouse |
| Nothing? | Leave the part out, without a gap |
| Another language? | Try text about a third longer, and right to left if you support it |
| Zoom and large text? | No fixed heights around text |

## Access

| Check | How |
|---|---|
| **The right element** | A link goes somewhere. A button does something |
| **Name** | What people see is in the name that assistive technology reads |
| **Keys** | Everything a mouse does. The [ARIA patterns](https://www.w3.org/WAI/ARIA/apg/patterns/) say what people expect |
| **Focus** | Visible (WCAG 2.4.7), not covered (2.4.11), and 3:1 against what's around it (1.4.11) |
| **Target** | At least 24 × 24px, or enough space around it (2.5.8). Better 44 × 44px |
| **Motion** | Less of it, or none, with `prefers-reduced-motion` |

A mistake in a component is copied everywhere. So is its fix.

## Example: Clickable Cards

People expect to press anywhere on a card. Many systems get this wrong:

**Before:**

```html
<a href="/tomatoes" aria-label="View Tomatoes">
  <article role="link" tabindex="0">
    <h3>Tomatoes</h3>
    <button onclick="event.stopPropagation()">Save</button>
  </article>
</a>
```

- A button inside a link isn't valid HTML, and screen readers may not say there are two controls
- With `aria-label`, the farm and the weight aren't read as part of the link
- `Tab` stops twice at the same thing

**After:**

```html
<article class="card">
  <h3><a class="card__link" href="/tomatoes">Tomatoes</a></h3>
  <p>Hill Farm · 1 kg</p>
  <button type="button" aria-pressed="false" aria-label="Save Tomatoes">Save</button>
</article>
```

```css
.card { position: relative; }
.card__link::after { content: ""; position: absolute; inset: 0; } /* covers the card */
.card button { position: relative; z-index: 1; }                  /* stays above it */
```

- One link with a short name, and one button beside it
- Pressing the text or the image opens it
- The technique is described in Heydon Pickering's [Inclusive Components](https://inclusive-components.design/cards/). Its cost: selecting the card's text with a mouse is difficult

Open `examples/card.html` to try it.

**If you select cards** instead of opening them, use checkboxes or radio buttons, with the card as the label. `aria-selected` only works in roles such as `option`, `row` or `tab`.

## Sizes

- **A component adapts to its space,** not to the screen. The same card can be in a wide page or a narrow panel. Use container queries, or a grid that decides
- **The parent sets the space around it.** Components don't have outer margins
- **Test every width,** not only the breakpoints

## Docs

- Show the real component, not a picture of it. Pictures get old
- Put the most common use first, ready to copy
- Show a good and a bad use, with the reason
- Keep the docs next to the code, and change them together
- Link what it's made of, and where it's used

## Ready to Publish?

- [ ] Someone who didn't build it used it from the docs alone
- [ ] It's in a real page, with real content
- [ ] Every state was seen in a browser, in every theme
- [ ] Keyboard, zoom, 320px and an automated check
- [ ] It's clear when not to use it
