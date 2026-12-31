# Design QA

How to check that a built interface matches its design and its design system. Use it to review a pull request, a Storybook story, or a running page.

Design QA compares a build with a decision someone already made. To judge whether the decision was a good one, run a design critique instead. For a full accessibility review, run an accessibility audit; only the checks that belong to every build are here.

## Before You Start

Find the source of truth, in this order:

1. **The spec or design file** for this screen or component
2. **The design system**: token files, component docs, Storybook stories
3. **The nearest existing screen** that uses the same components

Report which one you compared against. If there is none, say so and check only for internal consistency. Never invent an expected value: "the padding should be 24px" needs a source.

## The Six Passes

Work in this order. The first two run on code alone, so they are the cheapest.

### Pass 1: Tokens

Search the changed files for hardcoded values:

```bash
# Hex, rgb and hsl colors
grep -rnE '#[0-9a-fA-F]{3,8}\b|rgba?\(|hsla?\(' src --include='*.css' --include='*.tsx'

# Pixel values in spacing, type and radius
grep -rnE '(margin|padding|gap|font-size|border-radius)[^;]*[0-9]+px' src --include='*.css'

# Arbitrary values in Tailwind classes
grep -rnE '\-\[[^]]+\]' src --include='*.tsx'
```

Adjust the paths and extensions to the project. For each hit, decide:

| Finding | Action |
|---------|--------|
| A token has the same value and the right meaning | Replace it with the token |
| A token has the same value but a different meaning | Don't use it. Look for the right semantic token, or flag a missing one |
| No token is close | Flag it as a possible gap in the system, not only as an error in the build |
| It's in the token files, an SVG asset or a test | Ignore it |

### Pass 2: Components

- [ ] Existing components are used where the system has one
- [ ] Nothing is rebuilt locally that differs from a system component only in style
- [ ] Variants and props are the documented ones
- [ ] No overrides change a component's color, type or radius from outside

### Pass 3: States

Trigger each state in the running interface. Reading the code shows that a state exists, not that it works.

| State | How to trigger it |
|-------|------------------|
| **Hover** | Move the pointer over it |
| **Focus** | Reach it with Tab, not with a click |
| **Active** | Press and hold |
| **Disabled** | Set the condition that disables it, then try the pointer and the keyboard |
| **Loading** | Slow the network down |
| **Empty** | Remove the data |
| **Error** | Block the request or return a 500 |
| **Success** | Complete the action |

A state that's in the spec and missing from the build is at least a 3, if people can reach it.

### Pass 4: Layout

Take a screenshot at each of the project's own breakpoints, one pixel below each, and at 320px. If the project has none, use 320, 768, 1024 and 1440px.

- [ ] No horizontal scrolling at 320px
- [ ] Elements reflow, stack or hide as specified
- [ ] Line length and container width stop growing on wide screens
- [ ] Nothing is covered by a sticky header or footer
- [ ] Measured spacing, type size, weight and line height match the spec

Measure with computed styles. A screenshot is good for finding a difference and bad for naming its size.

### Pass 5: Content

| Test with | Look for |
|-----------|----------|
| The longest realistic text, and text 30% longer than the English | Overflow, clipping, broken wrapping |
| One character, or nothing | Collapsed layout, odd gaps |
| 0, 1, 2 and 1,000 items | Plurals, number formatting, scrolling |
| A name with accents, an ampersand and quotes | Encoding errors |
| A missing image | Broken image icon, layout shift |

### Pass 6: Motion and Access

- [ ] Duration and easing use the motion tokens
- [ ] With `prefers-reduced-motion: reduce`, movement is removed or replaced with a fade
- [ ] Every control can be reached and used with the keyboard, and focus is always visible
- [ ] Focus moves into a dialog when it opens and returns when it closes
- [ ] An automated check such as axe reports no violations. It finds only part of the problems, so it can fail a build but never pass one
- [ ] Pointer targets are at least 24×24px, the WCAG 2.2 AA minimum, or meet its spacing exception. Aim for 44×44px on touch screens

## Severity

| | Means | Examples | When to fix |
|---|---|---|---|
| **4** | Someone can't finish, or loses something they can't get back | The button does nothing. A control can't be reached with the keyboard | Now: before merging |
| **3** | They struggle, make mistakes or give up | No error message. The layout breaks at a supported width | Now: before release |
| **2** | They're slowed down, but manage | The wrong variant. Text cut in a list | Next |
| **1** | Noticed, with no effect on the task | The wrong spacing token. A 1px difference | Later |

Rate it by the person who's affected most. A problem with the keyboard is a 4 if it blocks the task, even if everything works with a mouse.

## Reporting

Lead with the verdict, then list issues from most to least severe:

```
## Design QA: [Screen or component]

**Verdict:** [Ready / Ready after fixing the 4s and 3s / Not ready]
**Compared against:** [Spec, design file or system version]
**Checked at:** [Widths, browsers, themes]
**Not checked:** [Anything you couldn't run or see]

1. [3] Payment form: no message when the card is declined
   Expected: inline error under the card field (spec, "Declined card")
   Actual: the button returns to its default state and nothing else changes
   Fix: show the form error in the catch branch of submitPayment (checkout.tsx:84)
```

**Rules:**
- One issue per entry, with a fix that names a token, component or line of code
- Group repeats: "12 hardcoded grays in 4 files" is one issue
- Always fill in "Not checked". A pass you skipped is not a pass

### Before and After

| Weak | Strong |
|------|--------|
| "Spacing looks off on the card" | "Card padding is 16px. The spec says `space.6` (24px). Replace `p-4` with `p-6` in card.tsx:12" |
| "Colors don't match" | "The border uses `#e5e5e5`. The token for this job is `color.border.divider` (`#d9ddd3`)" |
| "Test on mobile" | "At 320px the date picker opens 40px past the right edge. Use the bottom sheet variant below 768px" |

## Automating It

Automate the passes that catch the same mistakes twice.

| Check | Tool | When it runs |
|-------|------|-------------|
| Hardcoded values | Stylelint, or ESLint for classes and inline styles | Every commit |
| Visual changes in components | Chromatic, or Storybook with Playwright | Every pull request |
| Visual changes in pages | Playwright screenshots, Percy, BackstopJS | Every pull request |
| Accessibility rules | axe-core, in Storybook or end-to-end tests | Every pull request |

**For screenshot tests:**
1. A person approves the first baseline
2. Freeze dates, random data and animation, or the tests will fail at random
3. Cover light and dark, and the narrowest and widest layouts
4. Review every difference. Never update baselines only to make a build pass

## Fix the Cause

When an issue type repeats, change what comes before the build:

| Repeated issue | Change |
|---------------|--------|
| Missing states | Ask for a list of states in the spec |
| Wrong tokens | Add a lint rule. Check that the token names are clear |
| Local copies of components | Find out what the system component couldn't do |
| Layout breaks | Specify behavior between breakpoints, not only at them |
| Overflow | Design with the longest content first |
| An AI agent repeats a mistake | Add a check, or a line to its instructions. See `systems-for-agents.md` |
