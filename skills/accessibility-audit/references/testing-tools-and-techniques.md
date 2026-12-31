# Testing Tools and Techniques

## Before You Start

- Test the version people will use, with real content
- List the states: menu open, dialog open, form with errors, empty, loading, dark mode
- Write down the browser, the size and the date

## Scans

| Tool | Good for |
|---|---|
| **axe DevTools** | Everyday checks, with few false alarms |
| **WAVE** | Seeing the problems on the page |
| **Accessibility Insights** | Guided manual checks |
| **Lighthouse** | A quick look. It runs some of axe's rules |
| **Pa11y** | Many pages from the command line |

**Reading the results:**
- **Violations** are likely failures. Confirm them
- **Needs review** (or "incomplete") is work for you, not a pass. Text over an image often ends up here
- **Best practice** isn't WCAG. In axe, look at the tags: `wcag2a` and `wcag2aa` are criteria, `best-practice` isn't
- **A score isn't a result.** A page with a Lighthouse score of 100 can be impossible to use with a keyboard

### Run axe in a Real Browser

```javascript
import { test, expect } from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';

const tags = ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa'];

test('checkout has no detectable failures', async ({ page }) => {
  await page.goto('/checkout');
  expect((await new AxeBuilder({ page }).withTags(tags).analyze()).violations).toEqual([]);

  // Scan the open dialog too
  await page.getByRole('button', { name: 'Edit address' }).click();
  expect((await new AxeBuilder({ page }).withTags(tags).analyze()).violations).toEqual([]);
});
```

Leave out the `wcag21` tags and you'll miss every criterion that was added in 2.1.

`jest-axe` checks components without a browser, but it can't check contrast, because nothing is drawn.

## Keyboard

| Key | Does |
|---|---|
| `Tab`, `Shift + Tab` | Next, previous |
| `Enter` | Follows a link, presses a button |
| `Space` | Presses a button, checks a box |
| Arrows | Move inside radio buttons, tabs, menus and sliders |
| `Escape` | Closes a dialog or a menu |

On a Mac, Safari skips links with `Tab` unless you turn it on in its settings, under Advanced.

1. Start at the top, and press `Tab` until the end. Is anything missing, or out of order?
2. Watch the focus. Does it disappear, or go behind something?
3. Use each control with its own keys
4. Open and close each dialog and menu. Where does the focus go?
5. Submit the form with errors. Can you find them and fix them?
6. Finish the whole task

### Record It With a Script

An agent can do this and report exactly what happened:

```javascript
// Lists where Tab goes, with the role and name of each stop
const stops = [];
for (let i = 0; i < 60; i++) {
  await page.keyboard.press('Tab');
  const stop = await page.evaluate(() => {
    const el = document.activeElement;
    if (!el || el === document.body) return null;
    const box = el.getBoundingClientRect();
    const style = getComputedStyle(el);
    return {
      tag: el.tagName.toLowerCase(),
      text: (el.getAttribute('aria-label') || el.innerText || el.id || '').trim().slice(0, 60),
      size: `${Math.round(box.width)}x${Math.round(box.height)}`,
      outline: `${style.outlineStyle} ${style.outlineWidth}`,
    };
  });
  if (!stop) break;
  stops.push(stop);
}
console.table(stops);
```

Then compare the list with everything that can be clicked. What's in the page but not in the list can't be reached. `outline: none` is only a hint, since focus can also be shown in other ways, so take a screenshot.

**Playwright checks names and roles too:** `await expect(page.getByRole('main')).toMatchAriaSnapshot()` saves the accessibility tree and shows when it changes.

## Contrast

Calculate it from the real colors, including transparency and what's behind:

```javascript
const lum = (hex) => {
  const [r, g, b] = [1, 3, 5].map((i) => parseInt(hex.slice(i, i + 2), 16) / 255)
    .map((c) => (c <= 0.04045 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4));
  return 0.2126 * r + 0.7152 * g + 0.0722 * b;
};
const contrast = (a, b) => {
  const [hi, lo] = [lum(a), lum(b)].sort((x, y) => y - x);
  return (hi + 0.05) / (lo + 0.05);
};
contrast('#999999', '#ffffff'); // 2.85
```

**Don't round up.** 4.48:1 fails. For text on a photo, measure the lightest and the darkest areas behind it.

## Zoom, Spacing and Movement

| Test | How | Look for |
|---|---|---|
| **Zoom 200%** | Browser zoom | Text or controls that disappear or overlap |
| **Reflow** | A window 1280px wide, at 400%. Or 320px wide | Scrolling sideways |
| **Text spacing** | The script below | Text that's cut off |
| **Orientation** | Turn the phone or the emulator | A message asking you to turn it back |
| **Reduced motion** | Developer tools, Rendering | Things that still move |
| **Forced colors** | Developer tools, Rendering | Icons, borders or selected items that disappear |

```javascript
const s = document.createElement('style');
s.textContent = `* { line-height: 1.5 !important; letter-spacing: 0.12em !important; word-spacing: 0.16em !important; }
p { margin-bottom: 2em !important; }`;
document.head.append(s);
```

## Screen Readers

**This part is for a person.** An agent can prepare the steps and write down the results, but can't listen.

In [WebAIM's 2024 survey](https://webaim.org/projects/screenreadersurvey10/), the most common were NVDA (used by 66%) and JAWS (61%), both on Windows, then VoiceOver on a Mac (44%). If you can only test one, NVDA is free and widely used. Test on a phone too if people use your product there.

| | VoiceOver (Mac) | NVDA (Windows) |
|---|---|---|
| **Start or stop** | `Cmd + F5` | `Ctrl + Alt + N`, then `NVDA + Q` to stop |
| **Next, previous** | `VO + →`, `VO + ←` | `↓`, `↑` |
| **Press** | `VO + Space` | `Enter` |
| **List headings, links, landmarks** | `VO + U` | `NVDA + F7` |
| **Next heading** | `VO + Cmd + H` | `H` |
| **Next field** | `VO + Cmd + J` | `F` |
| **Stop talking** | `Ctrl` | `Ctrl` |

`VO` is `Ctrl + Option`. `NVDA` is usually `Insert`.

**A script to give someone:**
1. Without looking, find out what page this is and what you can do
2. Go through the headings. Do they describe the page?
3. Finish the task
4. Make a mistake on purpose. How do you find out?
5. Open and close a dialog. Do you know where you are?

**Someone new to screen readers** can find missing names and silent errors. They can't tell if it's comfortable to use. For that, ask people who use one every day.

## In the Build

1. **Lint:** `eslint-plugin-jsx-a11y` for React, `eslint-plugin-vuejs-accessibility` for Vue, `@angular-eslint` for Angular. Svelte warns by itself
2. **Components:** axe on each one, in every state
3. **Main tasks:** the Playwright test above, plus a keyboard test that finishes the task

```yaml
name: accessibility
on: [pull_request]
jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with: { node-version: 'lts/*', cache: npm }
      - run: npm ci
      - run: npx eslint . --max-warnings 0
      - run: npx playwright install --with-deps chromium
      - run: npx playwright test
```

**On an old project with many errors,** save today's list and block only new ones. Then make the list shorter every week. If the build fails from the first day, someone will turn it off.

## How Long It Takes a Person

| | One page | What you get |
|---|---|---|
| **Quick look** | About 30 minutes | Scan, keyboard, zoom. Enough to find large problems |
| **Full audit** | Two to four hours | All five layers and the report |

These are rough estimates. A page with a map, an editor or a calendar takes longer.

## Before There's Code

In a design, check contrast, target sizes, color alone, visible labels, error messages and the focus style. Then write down what the design can't show: heading levels, focus order, names of icons, and alt text.
