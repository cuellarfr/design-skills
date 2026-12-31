# Accessibility Rules for Coding Agents

Rules to paste into your project, so agents write accessible interfaces from the start. Without them, they often write markup that looks right but doesn't work with a keyboard or a screen reader.

## Where It Goes

| Agent | File |
|---|---|
| **Codex, and many others** | `AGENTS.md` |
| **Grok Build** (formerly Cursor) | `AGENTS.md`, or `.cursor/rules/accessibility.mdc` |
| **Claude Code** | `CLAUDE.md`. If you already have `AGENTS.md`, add a line with `@AGENTS.md` |
| **GitHub Copilot** | `.github/copilot-instructions.md` or `AGENTS.md` |

Agents change where they look, so check their documentation. Keep one copy, and remove what doesn't apply to your project.

## The Rules

```markdown
## Accessibility

Interfaces must meet WCAG 2.2 AA. If a request conflicts with these rules,
say so and suggest an accessible way to do it.

### HTML first
- `<button type="button">` for actions, `<a href>` for navigation. Never a
  clickable `<div>` or `<span>`.
- Real headings, lists, tables and landmarks. Choose heading levels by
  structure, not by size.
- ARIA only when HTML can't do it. A role doesn't add keyboard support.
- For dialogs, use `<dialog>` with `showModal()`. For comboboxes, tabs, menus
  and date pickers, use the project's component library or a tested one.

### Names
- Every field has a visible `<label>`. A placeholder isn't a label.
- Every button and link has a name. An icon alone needs `aria-label`, and
  `aria-hidden="true"` on the icon.
- The name includes the visible text.
- Images have `alt`. Use `alt=""` if they're decorative. If you don't know what
  an image is for, ask.

### Keyboard and focus
- Everything works with a keyboard, in an order that makes sense.
- Never remove the focus outline without a visible replacement.
- Never use a `tabindex` above 0.
- Opening a dialog moves focus into it. Closing it puts focus back.
- When the focused element is removed, move focus somewhere useful.

### States and messages
- Update `aria-expanded`, `aria-selected`, `aria-pressed` and `aria-invalid`
  when the state changes.
- Messages that appear without moving focus go in a `role="status"` that's
  already on the page.
- Errors are in text, next to the field, connected with `aria-describedby`.
  Keep what people typed.

### Looks
- Contrast: 4.5:1 for text, 3:1 for large text and for the parts of controls.
  Calculate it. Include placeholders, hover and dark mode.
- Never use color alone.
- Targets are at least 24 x 24px. Prefer 44 x 44px for touch.
- Works at 320px wide and at 200% zoom.
- Respect `prefers-reduced-motion`. Nothing starts moving or playing alone.

### Forms
- `autocomplete` on fields about the person.
- Never block pasting, or password managers.
- Don't ask twice for the same thing.
- Anything done by dragging also works with buttons.

### Before you finish
- Press Tab through what you changed, or say that you didn't.
- Run the project's accessibility tests in every state you added.
- In tests, find elements by role and name.
- Never say that it "is accessible" or "passes WCAG". Say what you tested, and
  what a person still has to check.
```

## Rules Aren't Enough

Agents forget rules in long sessions. Add a check that doesn't:

1. **Lint,** on every change
2. **axe tests,** in every state
3. **A person,** for alt text, reading, and screen readers

The setup is in `references/testing-tools-and-techniques.md`.

## If the Agent Ignores a Rule

Say what's wrong and what you expect: "The filter is a `<div>`. Make it a `<button>`, and show me where Tab goes before and after." If it keeps happening, fix the shared component, so there's a right one to copy.
