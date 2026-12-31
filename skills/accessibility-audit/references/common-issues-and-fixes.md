# Common Issues and Fixes

Fourteen problems, with code before and after. The percentages are from [WebAIM's report](https://webaim.org/projects/million/) of a million home pages in February 2026.

Severity depends on where the problem is and who it affects, so rate it in its context.

## 1. Low Contrast Text

**1.4.3 (AA)** · 83.9% of pages

```css
/* Before: 2.85:1 on white */
.help { color: #999999; }

/* After: 7:1 on white */
.help { color: #595959; }
```

| On white | Ratio | Use for |
|---|---|---|
| `#595959` | 7.0:1 | Any text, also at AAA |
| `#767676` | 4.54:1 | Any text at AA. It fails on a light gray background |
| `#949494` | 3.03:1 | Large text and control borders only |

Check placeholders, text over images, links, hover states and dark mode. Change the color token, not each place that uses it.

## 2. Images Without Alt Text

**1.1.1 (A)** · 53.1% of pages

```html
<!-- Before -->
<img src="tomatoes.jpg">
<a href="/"><img src="logo.svg"></a>
```

```html
<!-- After -->
<img src="tomatoes.jpg" alt="Vine tomatoes, still on the stem">
<a href="/"><img src="logo.svg" alt="Corner Grocery, home"></a>
<img src="wave.svg" alt="">
```

| The image | Alt text |
|---|---|
| Adds nothing, or repeats the text next to it | `alt=""` |
| Is a link or a button | Where it goes, or what it does |
| Shows something | What matters about it here |
| Contains text | The same text |
| Is a chart or diagram | The main point. Put the data in a table nearby |

Don't start with "Image of". Without an `alt` attribute, some screen readers read the file name. An agent can draft alt text, but someone who knows why the image is there should check it.

## 3. Fields Without a Label

**1.3.1, 4.1.2 (A)** · 51% of pages

```html
<!-- Before: the label isn't connected, and the placeholder disappears -->
<span>Email</span>
<input type="email" placeholder="you@example.com">
```

```html
<!-- After -->
<label for="email">Email</label>
<input type="email" id="email" name="email" autocomplete="email">

<!-- For a group -->
<fieldset>
  <legend>Delivery time</legend>
  <label><input type="radio" name="time" value="am"> Morning</label>
  <label><input type="radio" name="time" value="pm"> Afternoon</label>
</fieldset>
```

A placeholder can give a field a name in the code, but it's not a good label: it disappears when people type.

## 4. Links and Buttons Without a Name

**4.1.2, 2.4.4 (A)** · Empty links on 46.3% of pages, empty buttons on 30.6%

```html
<!-- Before -->
<button><svg viewBox="0 0 16 16"><path d="M3 3l10 10M13 3L3 13"/></svg></button>
```

```html
<!-- After: visible text is best -->
<button type="button">Close</button>

<!-- After: an icon alone -->
<button type="button" aria-label="Close">
  <svg aria-hidden="true" viewBox="0 0 16 16"><path d="M3 3l10 10M13 3L3 13"/></svg>
</button>
```

## 5. The Same Name Many Times

**Often good practice.** It fails 2.4.4 (A) if a link's context doesn't make it clear either.

```html
<!-- Before: six buttons that say "Remove" -->
<button type="button">Remove</button>
```

```html
<!-- After -->
<button type="button">Remove <span class="visually-hidden">vine tomatoes</span></button>
```

```css
.visually-hidden {
  position: absolute; width: 1px; height: 1px; margin: -1px; padding: 0;
  overflow: hidden; clip-path: inset(50%); white-space: nowrap; border: 0;
}
```

**Keep the visible words in the name, in the same order** (2.5.3). If the button says "Remove" and its `aria-label` says "Delete tomatoes", people using voice control say "click Remove" and nothing happens.

## 6. No Page Language

**3.1.1 (A)** · 13.5% of pages

```html
<html lang="en">
```

Without it, a screen reader may read English with Spanish pronunciation. Check that it changes on translated pages.

## 7. Things That Look Like Something Else

**1.3.1, 2.1.1, 4.1.2 (A)**

```html
<!-- Before -->
<div class="title">Your cart</div>
<div class="btn" onclick="pay()">Pay now</div>
```

```html
<!-- After -->
<h2>Your cart</h2>
<button type="button" onclick="pay()">Pay now</button>
```

| It does this | Use |
|---|---|
| Goes to another page | `<a href>` |
| Does something here | `<button>` |
| Titles a section | `<h1>` to `<h6>`, chosen by structure and not by size |
| Lists things | `<ul>` or `<ol>` |
| Compares data | `<table>`, with `<th scope>` |
| Marks an area | `<header>`, `<nav>`, `<main>`, `<footer>` |

## 8. Focus You Can't See

**2.4.7 (AA)**, and **2.4.11 (AA)** when something covers it

```css
/* Before */
*:focus { outline: none; }

/* After */
:focus-visible { outline: 3px solid #1a5fb4; outline-offset: 2px; }

/* Leave room for a header that stays on screen */
html { scroll-padding-top: 6rem; }
```

The outline needs 3:1 against what's around it, on every background you use. Also check cookie banners and chat buttons, which can cover the focused element at the bottom.

## 9. Dialogs

**2.4.3, 4.1.2 (A)**

Use the native element. With `showModal()`, the browser blocks the page behind, closes with Escape, and puts focus back.

```html
<!-- After -->
<button type="button" id="edit">Edit address</button>

<dialog id="address" aria-labelledby="address-title">
  <h2 id="address-title">Edit address</h2>
  <form method="dialog">
    <label for="street">Street</label>
    <input id="street" name="street" autocomplete="street-address">
    <button value="save">Save</button>
    <button value="cancel" formnovalidate>Cancel</button>
  </form>
</dialog>

<script>
  const dialog = document.getElementById('address');
  document.getElementById('edit').addEventListener('click', () => dialog.showModal());
</script>
```

- Focus goes to the first control. If the dialog starts with a long text, put `tabindex="-1"` and `autofocus` on the title instead
- If the button that opened it is gone, such as after deleting an item, move focus to something useful
- `Tab` may leave the dialog for the browser's own buttons. That's expected. It shouldn't reach the page behind
- `show()` and the `open` attribute don't block the page. Use `showModal()`

## 10. Menus, Tabs and Dropdowns Made by Hand

**2.1.1, 4.1.2 (A)**

```html
<!-- Before -->
<div class="dropdown" onclick="toggle()">Choose a day</div>
```

```html
<!-- After: a native select -->
<label for="day">Delivery day</label>
<select id="day" name="day">
  <option>Monday</option>
  <option>Tuesday</option>
</select>

<!-- After: something that opens and closes -->
<button type="button" aria-expanded="false" aria-controls="details">Delivery details</button>
<div id="details" hidden>We deliver between 9 am and noon.</div>

<script>
  const toggle = document.querySelector('[aria-controls="details"]');
  toggle.addEventListener('click', () => {
    const open = toggle.getAttribute('aria-expanded') === 'true';
    toggle.setAttribute('aria-expanded', String(!open));
    document.getElementById('details').hidden = open;
  });
</script>
```

**Adding roles isn't enough.** `role="combobox"` promises arrow keys, Escape and an announced option. If you don't build all of it, the control is worse than before. For a list you can search, tabs or a date picker, use a tested library, or follow the [ARIA patterns](https://www.w3.org/WAI/ARIA/apg/patterns/) completely.

**A site menu isn't `role="menu"`.** That role is for menus like those in a desktop app. Use a list of links inside `<nav>`.

## 11. Errors Only in Red

**1.4.1, 3.3.1 (A), 3.3.3 (AA)**

```html
<!-- After -->
<div id="error-summary" tabindex="-1" aria-labelledby="error-title">
  <h2 id="error-title">There's 1 problem</h2>
  <ul><li><a href="#postcode">Enter a postcode, such as 94110</a></li></ul>
</div>

<label for="postcode">Postcode</label>
<input id="postcode" name="postcode" autocomplete="postal-code"
       aria-invalid="true" aria-describedby="postcode-error">
<p id="postcode-error">Enter a postcode, such as 94110</p>
```

After people submit, move focus to the summary: `document.getElementById('error-summary').focus()`. In a short form, move it to the first field with an error. Keep everything they typed.

## 12. Messages Nobody Hears

**4.1.3 (AA)**

```html
<!-- After: the empty region is on the page from the start -->
<div role="status" id="message"></div>

<script>
  function say(text) { document.getElementById('message').textContent = text; }
</script>
```

- **Add the region first, then the text.** If both appear together, some screen readers say nothing
- `role="status"` waits for a pause. `role="alert"` interrupts, so keep it for urgent problems
- Don't announce everything. Say "42 results", not each result

## 13. Small Targets

**2.5.8 (AA)**

```css
/* Before: 16px, side by side */
.icon-button { width: 16px; height: 16px; padding: 0; }

/* After: the icon stays small, and the target grows */
.icon-button { min-width: 44px; min-height: 44px; }
.icon-button svg { width: 16px; height: 16px; }
```

AA asks for 24px, or enough space. 44px is AAA, and a better default for touch.

## 14. Only Dragging

**2.5.7 (AA)**, and **2.1.1 (A)** if the keyboard doesn't work either

```html
<!-- After: dragging still works, and so do the buttons -->
<ul>
  <li draggable="true">Milk
    <button type="button" aria-label="Move milk up">↑</button>
    <button type="button" aria-label="Move milk down">↓</button>
  </li>
</ul>
<div role="status" id="moved"></div>
```

After a move, keep focus on the button, and say the new position: "Milk, 2 of 6". If the item can't go any further, don't disable the button that has focus.
