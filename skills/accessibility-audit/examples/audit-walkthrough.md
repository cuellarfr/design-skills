# Auditing a Checkout Page

A complete audit of a small page, by an agent with a browser. The shop is made up, but the page is real: `checkout-before.html`. The results come from testing it with axe-core 4.14.1 and Chromium 161. Open the page and try each step yourself.

## 1. Scope

**The request:** "Is our checkout accessible?"

**The task:** change the address and pay, from the cart to the thank-you message.

**States:** as it loads, with the address box open, with an error, after removing an item, and after paying.

**Can't test here:** screen readers, a real phone, or what it's like for disabled people.

## 2. The Five Layers

### Scan

| Result from axe | Elements | Criterion |
|---|---|---|
| Fields without a label | 2 | 4.1.2 (A) |
| Images without alt text | 2 | 1.1.1 (A) |
| Low contrast | 1 | 1.4.3 (AA) |
| No page language | 1 | 3.1.1 (A) |

It also marked four elements for review, and said that the page has no `<main>` and no `<h1>`. Both are best practices, not WCAG failures.

The results were **exactly the same** with the address box open and with an error on the screen. Neither state is right, as the next layers show.

### Keyboard

Where `Tab` goes, from the script in `references/testing-tools-and-techniques.md`:

| Stop | Size | Outline |
|---|---|---|
| Quantity (tomatoes) | 64 × 42 | None |
| ✕ | 16 × 16 | None |
| ♡ | 16 × 16 | None |
| Quantity (bread) | 64 × 42 | None |
| ✕ | 16 × 16 | None |
| ♡ | 16 × 16 | None |
| Email | 193 × 42 | None |

**"Edit address" and "Pay $10" aren't in the list.** Someone without a mouse can fill in their email, and never pay.

With a mouse, the address box opens, but focus stays on the page. `Tab` goes to the email field behind it first, and `Escape` does nothing. After removing an item, focus is lost.

### Names, Roles and States

From the accessibility tree:

```text
- text: Your cart
- img
- text: Vine tomatoes, $4
- textbox: "1"
- button "✕"
- button "♡"
...
- text: Pay $10
```

"Your cart" is text, not a heading. The quantity field has a value and no name. "Pay $10" is text, not a button.

### Look

| Check | Result |
|---|---|
| Help text, `#999` on white | 2.85:1. Fails |
| 320px wide | No scrolling sideways |
| The ✕ and ♡ buttons, 16px | **They pass.** There are 28px between their centers, so the 24px circles don't touch |
| Email with an error | Only the border changes color |

### The Whole Task

Pressing "Pay" without an email turns the border red. There's no text, and focus doesn't move. When an item is removed, "Removed" appears in a corner for two seconds, outside any live region.

## 3. The Answer

> **People who don't use a mouse can't pay.** "Pay $10" and "Edit address" don't work with a keyboard. For screen reader users, the quantity fields have no name, and errors and messages aren't announced. The page fails WCAG 2.2 AA.
>
> **Fix first:** turn "Pay" and "Edit address" into real buttons.

## 4. Findings

| # | What's wrong | Criterion | Severity | Priority | Found by axe? |
|---|---|---|---|---|---|
| 1 | "Pay" only works with a mouse | 2.1.1, 4.1.2 (A) | 4 | Now | No |
| 2 | The address can't be changed with a keyboard, and the box doesn't take focus | 2.1.1, 2.4.3, 4.1.2 (A) | 4 | Now | No |
| 3 | You can't see where the focus is | 2.4.7 (AA) | 3 | Now | No |
| 4 | The quantity fields have no name | 1.3.1, 4.1.2 (A) | 3 | Now | Yes |
| 5 | The email error is only a red border | 1.4.1, 3.3.1 (A), 3.3.3 (AA) | 3 | Now | No |
| 6 | ✕ and ♡ don't say what they do, or to which item | 2.4.6 (AA) | 3 | Now | No |
| 7 | Help text at 2.85:1 | 1.4.3 (AA) | 3 | Now | Yes |
| 8 | Titles aren't headings | 1.3.1 (A) | 2 | Later | No |
| 9 | Focus is lost after removing an item | 2.4.3 (A) | 2 | Later | No |
| 10 | "Removed" and "Saved" aren't announced | 4.1.3 (AA) | 2 | Later | No |
| 11 | The email label is a placeholder, and there's no `autocomplete` | 3.3.2 (A), 1.3.5 (AA) | 2 | Later | No |
| 12 | No page language | 3.1.1 (A) | 2 | Later | Yes |
| 13 | Product images have no `alt` | 1.1.1 (A) | 1 | Later | Yes |

**The scan found 4 of 13,** and neither of the two that stop people. This is one small page, broken on purpose, so it isn't a statistic about scans.

**Look at 1 and 13.** Both fail a level A criterion. One stops people from buying, and the other makes no difference to most, because the product's name is right next to the image. That's why the level isn't the severity.

### One Finding in Full

> **"Pay $10" only works with a mouse** · Severity 4 · Now · Tested
>
> **Where:** checkout, at the bottom
> **Who it affects:** people who use a keyboard, a switch or voice control, and screen reader users, who hear text and not a button
> **What happens:** press `Tab` until the end of the page. Focus never reaches "Pay $10". The order can't be finished
> **WCAG:** 2.1.1 Keyboard (A), 4.1.2 Name, Role, Value (A)
>
> **Now:** `<div class="pay" onclick="pay()">Pay $10</div>`
> **Fix:** `<button class="pay">Pay $10</button>`, inside a `<form>`
> **Check:** `Tab` reaches it, and `Enter` and `Space` press it

### Good Practice

- Make ✕ and ♡ 44px. They pass, but they're hard to tap
- Add `<main>` and an `<h1>`
- Keep messages on the screen longer than two seconds

## 5. After the Fixes

`checkout-after.html` has all 13 fixes. The same tests again:

| Test | Result |
|---|---|
| axe, in five states | No violations, and nothing to review |
| Keyboard | Nine stops, all with a visible outline, including "Edit address" and "Pay $10" |
| Address box | Focus goes to "Street". `Escape` closes it, and focus goes back to "Edit address" |
| Error | Focus goes to the email field, and the text says "Enter an email address, such as ana@example.com" |
| Removing an item | Focus goes to "Your cart", and the live region says "Vine tomatoes removed" |
| Paying | Done with the keyboard alone. Focus goes to "Thank you", and the page title changes |

**What this doesn't say:** that the page is accessible. Nobody has listened to it with a screen reader, tried it with voice control, or used it on a phone. Those go in the report as "Not tested", with someone's name and a date.

## What Made the Difference

- It tested a task, not a page
- It opened every state before scanning
- It checked the rule before reporting the small buttons
- It put the effect on people before the criterion
- It ran the same tests again after the fixes
