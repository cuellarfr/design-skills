# Feature Spec Walkthrough

A finished spec for one feature of a made-up product, with notes on the decisions behind it. It follows `templates/feature-spec-template.md` and picks up a problem found in `interaction-audit-walkthrough.md`.

## Context

**Product:** TaskPilot, a fictional task manager for small teams
**Feature:** Edit a task's title, due date, priority and assignee directly in the task list
**Problem:** Every edit means opening a panel, changing one thing and closing it. That's three extra clicks for a quick change
**Done means:** Someone can change any of the four fields without leaving the list
**Out of scope:** Descriptions, comments and editing several tasks at once

## The First Draft

The first version of the spec looked like this:

> Users can click a field to edit it. Changes save automatically. Show an error if it fails.

It reads as complete, but whoever builds it still has to decide:

- Clicking a task already opens the panel. How does a click on the title know the difference?
- When does "automatically" happen: on every key, on Enter, or when the field loses focus?
- What happens to the text someone typed if saving fails?
- How does any of this work with a keyboard, or on a phone?

Each unanswered question becomes a guess in the code. The spec below answers them.

## Decisions for the Whole Row

| Decision | Choice | Why |
|----------|--------|-----|
| **How editing starts** | An edit button beside the title. The other three fields are buttons themselves | Clicking the title still opens the panel. Double-clicking also edits the title, as a shortcut for those who find it |
| **When it saves** | Each field saves on its own | People usually change one thing. There's no Save button to forget |
| **Waiting for the server** | Show the new value at once and save in the background | Edits are small and rarely fail |
| **When saving fails** | Keep what the person entered | Going back to the old value would throw away their work |

## Title

**Component:** `TextInput`
**Pointer:** The edit button appears on hover and on focus. On touch screens it's always visible
**Keyboard:** Enter saves, Escape cancels, Tab saves and moves on
**Saves:** On Enter, on Tab, or when the field loses focus

| State | What people see | Trigger |
|-------|----------------|---------|
| Default | Title as text | — |
| Hover | Edit button appears | Pointer over the row |
| Editing | Input with the title selected and a focus ring | Edit button, or double-click |
| Saving | The new title as text. After 1 second, a small spinner beside it | Save |
| Error | Input stays open with their text. Below it: "Couldn't save the title. Check your connection and try again." | Request fails |
| Invalid | "Enter a title for this task." Input stays open | Enter with an empty title |
| No permission | Title as text, with no edit button | View-only access |

**Edge cases:**

| Case | What happens |
|------|-------------|
| Empty, then the field loses focus | The old title comes back. Trapping focus in the field would be worse |
| Only spaces | Treated as empty |
| Over 200 characters | Typing past the limit is allowed, but not saving. The message counts down: "12 characters over the limit" |
| Someone else changed it meanwhile | The edit isn't saved yet. "Ana changed this title to 'Q3 budget'. Keep yours or use Ana's?" |

## Due Date

**Component:** `DatePicker`
**Pointer:** Click opens the calendar. Choosing a date saves and closes it
**Keyboard:** Enter or Space opens it, arrow keys move by day, Enter chooses, Escape closes without saving

| Case | What happens |
|------|-------------|
| No date | Shows "Add date". The calendar opens on today |
| Past date | Allowed. Shows "Overdue" in words as well as in the error color |
| Within 7 days | Relative: "Tomorrow", "In 3 days" |
| Later | Absolute: "Mar 28, 2027" |
| Narrower than 768px | Opens as a bottom sheet |

## Priority

**Component:** `PrioritySelector`
**Pointer:** Click opens a list of Urgent, High, Medium and Low. Choosing one saves and closes it
**Keyboard:** Enter or Space opens it, Up and Down move, Enter chooses, Escape closes

Each option has a color and a word. Color alone would leave out anyone who can't tell the colors apart.

## Assignee

**Component:** `AvatarSelector`
**Pointer:** Click opens a list of the team. Choosing someone saves and closes it
**Keyboard:** Same as Priority. Typing filters the list

| Case | What happens |
|------|-------------|
| Nobody assigned | Shows "Assign" with an empty avatar |
| More than 5 people | A search field appears at the top and has focus |
| The person left the team | Grayed avatar and "No longer on this team". Clicking opens the list |

The old flow took 4 clicks: open, search, find, choose. This one takes 2.

## Keyboard and Screen Reader

**Tab order in a row:** Checkbox → Title → Edit title → Priority → Due date → Assignee → next row

Tab only moves focus. It never opens a menu, so people can cross the row without changing anything.

| After | Focus goes to |
|-------|--------------|
| Saving the title with Enter | The edit button |
| Saving the title with Tab | Priority |
| Choosing a date, priority or person | The button that opened the list |
| Escape | The button that opened the editor |

| Moment | Announcement |
|--------|-------------|
| Editing starts | None added. Focus moves to an input labeled "Task title", and the screen reader reads it |
| Saved | "Title saved" |
| Failed | The error message, through `role="alert"` |

Button names include the task, so they make sense out of context: "Edit title, Q3 budget", "Priority: High, Q3 budget".

## Layout

| Width | What changes |
|-------|-------------|
| 320px | Title on the first line. Priority, date and assignee on the second. Pickers open as bottom sheets |
| 768px | One line. Pickers open as popovers |
| 1024px and up | Same, with full names beside the avatars |

## Acceptance Criteria

- [ ] Each of the four fields can be changed without opening the panel
- [ ] Clicking the title still opens the panel
- [ ] With the network off, a title edit shows the error and keeps the typed text
- [ ] Escape leaves the old value in all four fields
- [ ] A whole row can be edited with only a keyboard
- [ ] Tabbing across a row changes nothing
- [ ] At 320px, no picker goes past the edge of the screen
- [ ] With view-only access, no edit controls appear

## What the Spec Settled Early

| Question | Answer in the spec | If it had been left out |
|----------|-------------------|------------------------|
| What does Tab do? | Saves and moves on. Never opens a menu | Priority menus popping open while people tab through the list |
| What if saving fails? | The text stays in the field | Typed text lost, with only a brief message to say so |
| How does it work by touch? | The edit button is always visible | Title editing that depends on a double-click nobody finds |
| What if two people edit? | Ask which title to keep | One person's change silently overwritten |

Most of the spec covers what happens when things go wrong. The normal path took three lines.
