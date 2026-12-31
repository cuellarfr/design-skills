---
name: accessibility-audit
description: Find and fix what stops disabled people from using a page, component or flow, and check it against WCAG 2.2. Use when asked for an accessibility audit or review, to check keyboard access, contrast, form labels, headings or ARIA, to fix accessibility problems in code, to set up automated accessibility tests, or to make a coding agent write accessible interfaces from the start. Reports what was tested, what wasn't, and what a person still has to check.
---

# Accessibility Audit

Help teams find what stops people from using their product, and fix it. This skill draws on:

- **[WCAG 2.2](https://www.w3.org/TR/WCAG22/)** and its explanations, from the W3C, for the requirements
- **[WebAIM](https://webaim.org)** for testing methods and data about common errors
- **Sarah Horton and Whitney Quesenbery** (A Web for Everyone), **Laura Kalbag** (Accessibility for Everyone) and **Sheri Byrne-Haber** (Giving a Damn About Accessibility) for what goes beyond the requirements
- **Vitaly Friedman** for patterns that work for more people

The question is whether people can do what they came to do. WCAG is the best way to check most of it, but a page can meet every criterion and still be hard to use.

---

## What an Agent Can and Can't Do

| You can | You can't |
|---|---|
| Run a scan, and explain the results | Claim that a clean scan means an accessible page |
| Press keys in a real browser, and record where focus goes | Know how tiring or confusing it is |
| Read names, roles and states from the accessibility tree | Hear what a screen reader says |
| Calculate contrast, and measure sizes | Decide alone if alt text says the right thing |
| Fix the code, and test it again | Speak for disabled people |

## Rules for Evidence

1. **Say how you know.** Label each finding:
   - **Tested:** you ran it and saw it happen
   - **Read in code:** the code shows it, but you haven't run it
   - **Needs a person:** it depends on judgment, or on assistive technology
2. **Never say that a page "passes WCAG", "is compliant" or "is accessible".** Write "No failures found in what was tested", and list what wasn't
3. **Don't pretend to use a screen reader.** The accessibility tree shows what one receives, not what it says. Write "The button has no name", not "VoiceOver says 'button'"
4. **Only report a WCAG failure if a criterion requires it.** Everything else is good practice, and goes in its own list. The common mix-ups are in `references/wcag-checklist.md`
5. **Calculate contrast.** Don't estimate it from a screenshot
6. **Check automated results by hand.** Confirm each one, and look into those marked "needs review"

---

## Choose the Work

| The request | Do | Deliver |
|---|---|---|
| "Is this page accessible?" | The five layers below | A report |
| "Check this component" or a pull request | `templates/quick-checklist-template.md` | Findings with fixes |
| "Fix this" | Find the cause, fix it, test it again | Working code, and what changed |
| "Stop this from happening again" | Rules for agents, and automated tests | `templates/accessibility-rules-file.md` and a test in the build |
| "Do we meet the law?" | An audit, then a lawyer | Findings. Never a legal opinion |

---

## What to Aim For

**WCAG 2.2, level AA.** It has 55 criteria: 31 at level A and 24 at AA. To meet AA you need all of them.

**The level isn't the severity.** A, AA and AAA say which criteria belong to each target. A level A failure can be small, and an AA failure can stop someone completely.

**AAA isn't a goal for a whole site.** Choose the criteria that help your readers, such as larger targets or stronger contrast.

**Laws point to different versions.** As of December 2026:
- **United States, state and local governments:** WCAG 2.1 AA, by April 2027 or April 2028 depending on size ([ada.gov](https://www.ada.gov/resources/2024-03-08-web-rule/))
- **European Union:** the standard is EN 301 549. Its 2026 version uses WCAG 2.2, and the earlier one uses 2.1. Check which one applies to you

Meeting 2.2 AA also covers 2.1 AA. The one exception is 4.1.1 Parsing, which 2.2 removed because it's no longer useful. Laws change, so look them up and send legal questions to a lawyer.

---

## 1. Set the Scope

Write down:
- **The task:** "Buy groceries, from the cart to the confirmation". Test whole tasks, because one broken step stops everything
- **Pages and states:** empty, loading, error, open menus, dialogs, signed in. Scans only see what's on screen
- **Where:** browser, screen sizes, light and dark mode
- **What you can access,** and what you can't

**For a whole site,** test each template and shared component, the main tasks, and a few pages at random. The W3C describes this in [WCAG-EM](https://www.w3.org/WAI/test-evaluate/conformance/wcag-em/).

---

## 2. Test in Five Layers

Each layer finds things the others miss.

### Layer 1: Scan

Run axe, WAVE or Lighthouse in every state, not only when the page loads.

**A scan finds a lot, but not everything.** [Deque's study](https://www.deque.com/blog/automated-testing-study-identifies-57-percent-of-digital-accessibility-issues) of its own tools found 57% of the issues in first audits, and they came from 16 of the 50 criteria in WCAG 2.1 AA. A scan can tell that alt text is missing, not that it's wrong.

### Layer 2: Keyboard

Put the mouse away and finish the task.

- [ ] Everything that works with a mouse works with a keyboard
- [ ] You can always see where the focus is, and nothing covers it
- [ ] The order makes sense
- [ ] You can leave every component
- [ ] Opening a dialog moves focus into it. Closing it puts focus back
- [ ] After deleting or submitting something, focus isn't lost

### Layer 3: Names, Roles and States

Read the accessibility tree in the browser's developer tools.

- [ ] Every control has a name that says what it does
- [ ] The name includes the words people can see
- [ ] The role matches how it behaves
- [ ] States change when the control does: expanded, selected, checked, invalid
- [ ] Headings and landmarks describe the page
- [ ] Messages that appear without moving focus are in a live region

**Then ask a person to use a screen reader.** Give them the commands in `references/testing-tools-and-techniques.md`, and what to listen for.

### Layer 4: Look

- [ ] Text contrast is at least 4.5:1, or 3:1 for large text (24px, or 18.66px bold)
- [ ] The parts needed to recognize a control or a graphic have at least 3:1
- [ ] Nothing depends on color alone
- [ ] It works at 200% zoom, and at 320px wide without scrolling sideways
- [ ] Nothing gets cut off when text spacing increases
- [ ] Targets are at least 24 × 24px, or have enough space around them
- [ ] Movement can be paused, and respects "reduce motion"

### Layer 5: The Whole Task

- [ ] Errors say what's wrong and how to fix it, and keep what people typed
- [ ] People can paste passwords and codes, and use a password manager
- [ ] Nobody has to type the same thing twice
- [ ] There's enough time, or a way to get more
- [ ] Help is in the same place on every page
- [ ] Videos have captions
- [ ] Words are plain, and instructions come before the thing they explain

All 55 criteria, grouped by what you're testing, are in `references/wcag-checklist.md`.

---

## 3. Write the Findings

**Before:** "Improve form accessibility (WCAG 1.3.1)."

**After:**

> **The quantity field has no name** · Severity 3 · Tested
> **Where:** cart, every product
> **Who it affects:** people using a screen reader or voice control
> **What happens:** the field shows "1", but has no name in the accessibility tree. People can't tell which product it changes
> **WCAG:** 4.1.2 Name, Role, Value (A)
> **Fix:** a visible label: `<label for="qty-1">Quantity</label>`, with the product's name in hidden text before it
> **Check:** the accessibility tree shows "Vine tomatoes, Quantity"

- **One cause, one finding.** If a shared button fails on 40 pages, report the button once, with a count
- **Describe the effect on people** before the rule
- **Keep good practice apart** from WCAG failures

### Severity

Use the same scale as `design-critique` and `ux-research`. Rate it **for the people it affects**, not for the average visitor.

| Score | Meaning | Example |
|---|---|---|
| **4** | People can't finish, or lose data or money they can't get back | "Pay" only works with a mouse |
| **3** | People struggle, make mistakes or give up | A field with no name, body text at 2.8:1 |
| **2** | People are slowed down but manage | Six buttons that all say "Remove" |
| **1** | Noticed, with no effect | A decorative icon that gets read aloud |

### Priority

| Priority | What goes here |
|---|---|
| **Now** | Any 4. Any 3 in a main task |
| **Next** | Other 3s. Any 2 in a shared component |
| **Later** | The rest |

This is the order to fix things in, not a list of what's optional. To meet AA, every A and AA failure has to be fixed.

---

## 4. Fix the Cause

1. **Use the right HTML element.** A `<button>` comes with a role, focus and keyboard support. A `<div>` has none of them
2. **Fix the shared component,** not each page. A problem in a design system is copied everywhere, and so is its fix
3. **Use ARIA only when HTML can't do it.** ARIA changes what's announced, not what works. `role="button"` doesn't make anything respond to Enter. In WebAIM's 2026 report, pages with ARIA had 59 detected errors on average, and pages without it had 42. That doesn't prove ARIA caused them, but it doesn't fix a page by itself
4. **For complex controls,** use a well-tested library or the [ARIA Authoring Practices](https://www.w3.org/WAI/ARIA/apg/)
5. **Test again,** with the same steps that showed the problem. Then test what's around it

**Don't add an accessibility overlay.** A script that promises to fix a site in one line can't repair names, structure or keyboard support reliably, and may get in the way of people's own tools.

### Start With the Common Ones

Six problems make up 96% of the errors that [WebAIM](https://webaim.org/projects/million/) detected on a million home pages in February 2026:

| Problem | Pages | Criterion |
|---|---|---|
| Low contrast text | 83.9% | 1.4.3 (AA) |
| Images without alt text | 53.1% | 1.1.1 (A) |
| Fields without a label | 51% | 1.3.1, 4.1.2 (A) |
| Empty links | 46.3% | 2.4.4, 4.1.2 (A) |
| Empty buttons | 30.6% | 4.1.2 (A) |
| No page language | 13.5% | 3.1.1 (A) |

These are the errors a tool can detect. Keyboard problems don't appear in the list, and they stop more people completely.

Fixes for these and eight more are in `references/common-issues-and-fixes.md`.

---

## 5. Go Beyond the Checklist

- **Test with disabled people.** Three to five sessions show things no audit can. Choose people who know their assistive technology well, and pay them. One person can't speak for everyone. The `ux-research` skill helps to plan it, if it's installed
- **Write plainly,** and keep labels and errors visible
- **Prevent it:** give agents the rules file, add a scan to the build, and check designs before they're built

More in `references/beyond-wcag.md`.

---

## What to Hand Over

1. **The answer,** in two or three sentences: can people finish the task, and who can't?
2. **What to fix first**
3. **Findings,** by priority, each with a fix
4. **Good practice,** apart from the failures
5. **What works,** so nobody breaks it
6. **What wasn't tested,** and who should test it

Use `templates/audit-report-template.md`.

---

## Common Mistakes

| Mistake | Instead |
|---|---|
| Reporting the Lighthouse score as the result | Report what people can't do |
| Scanning only the page as it loads | Open every menu, dialog and error first |
| Adding `aria-label` everywhere | Use visible text and the right element |
| Calling a skipped heading level a WCAG failure | List it as good practice, unless the structure is wrong |
| Rating by level: A is critical, AA is moderate | Rate by what happens to people |
| Testing only with a screen reader | Include keyboard, zoom, contrast, voice control and plain language |
| Fixing at the end | Check the design, then each component |

---

## Files

**References**
- `references/wcag-checklist.md`: all 55 A and AA criteria by task, useful AAA ones, and what isn't a failure
- `references/common-issues-and-fixes.md`: 14 problems, with code before and after
- `references/testing-tools-and-techniques.md`: scans, keyboard scripts, the accessibility tree, screen reader commands, and tests in the build
- `references/beyond-wcag.md`: good practice for memory, reading, numbers, movement and older adults, and testing with disabled people

**Templates**
- `templates/audit-report-template.md`: the full report
- `templates/quick-checklist-template.md`: one page for a component or a pull request
- `templates/accessibility-rules-file.md`: rules for coding agents, ready to paste

**Examples**
- `examples/audit-walkthrough.md`: an audit of a made-up shop's checkout page, with real test results
- `examples/checkout-before.html` and `examples/checkout-after.html`: the page from the audit, to try yourself

## Related Skills

If they're installed, use `design-critique` for usability, `interaction-design` to specify keyboard behavior and states, `design-systems` to fix shared components, and `ux-research` to test with people.
