# Auditing a Task List

How to find out why a product feels clunky, and choose something better. TaskPilot is a made-up task manager for small teams, so the findings are examples and not test results.

## 1. The Request

> "People say it feels clunky. The design looks fine to us. Can you check?"

**The task to audit:** "During a meeting, add a task for Alex, due tomorrow. Then change the date of another one."

**Attention:** TaskPilot stays open all day, so it's a main tool. Adding a task is a quick visit inside it.

**What we have:** a version to use, and no usage data. That limits what we can say. We can count steps, but not how often people take them.

## 2. Do the Task, and Write Every Step

**Adding a task**

| # | Step | Helps? |
|---|---|---|
| 1 | Scroll to the end of the list, to find "Add task" | No |
| 2 | Press it. A new page opens, and the list disappears | No |
| 3 | Write the title | **Yes** |
| 4 | Choose the project, although they came from it | No |
| 5 | Choose the status "To do", the only one that makes sense | No |
| 6 | Look for Alex among 14 people, and choose | **Yes** |
| 7 | Open the calendar, and choose tomorrow | **Yes** |
| 8 | Skip seven more fields: description, tags, hours, start date, priority, watchers, files | No |
| 9 | Press "Save" | **Yes** |
| 10 | Go back to the list, and find the place again | No |

Ten steps, and four help. The other six are extra work.

**Changing a date:** open the task, find the date, change it, close the task. The date was already visible in the list.

## 3. Cause the Bad Moments

| We tried | What happened |
|---|---|
| Pressing "Save" twice | Two tasks, because nothing changes after the first press |
| Marking a task as done with no connection | It looks done. After reloading, it isn't, and nobody said so |
| Using only the keyboard | `Tab` skips the checkboxes |
| Dragging a task | Nothing shows where it will land. There's no other way to move it |
| Deleting | "Are you sure?" doesn't say which task. There's no undo |
| A list with no tasks | A blank page |

## 4. Findings

| # | What happens | Severity | How we know |
|---|---|---|---|
| 1 | "Done" can be lost without a message | 4 | Tested |
| 2 | Tasks can't be finished with a keyboard | 4 | Tested |
| 3 | Saving twice creates two tasks | 3 | Tested |
| 4 | Deleting can't be undone, and the question doesn't say what | 3 | Tested |
| 5 | Order can only be changed by dragging, with no sign of where it will land | 3 | Tested |
| 6 | Adding a task takes people out of the list | 2 | Tested. We assume it happens often |
| 7 | Changing a date needs the full task | 2 | Tested |
| 8 | An empty list doesn't say what to do | 2 | Tested |

**"Clunky" was three things:** losing work, extra steps, and not knowing if something worked. None is visible in a screenshot, which is why the design looked fine.

**Fix first:** 1 and 2. They're less visible in meetings than 6, but they do more harm.

**Before we redesign 6,** ask the team: how often do people add tasks, and which fields do they fill in? The answers may already be in the database.

## 5. Choose a Better Way to Add Tasks

**It should:** keep the list visible, need only a title, and let people add several in a row.

| Option | Good | Bad | |
|---|---|---|---|
| **The page, with fewer fields** | Cheap | People still lose their place | No |
| **A dialog** | Space for all the fields | Covers the list, for something small | No |
| **A row in the list** | Stays there. Good for several in a row | Little space | **Yes** |
| **Text that's understood:** "Budget, Alex, tomorrow" | Fast once you know it | Nobody guesses it. It can misunderstand | Later |

**Where do the 12 fields go?**

| Field | Decision |
|---|---|
| Title | The only required one |
| Person, date | In the row, optional |
| Project | The one they're in. They can see it |
| Status | "To do". Removed from the form |
| Description, tags, hours, start date, priority, watchers, files | In the task, for later |

**How it works**
- "Add task" is at the top, and always visible. The shortcut is shown next to it
- It opens a row with the cursor in the title
- `Enter` saves it, and opens another row. `Escape` closes it
- The person field shows the last people chosen first
- If saving fails, the row stays with the text, and a message in it
- If they close it with text written, it's kept as a draft

**Steps now:** press "Add task", write the title, choose Alex, choose tomorrow, press `Enter`. Five, and all of them help except the first.

**What we don't know:** if people will miss the other fields. Try it with five people before building it, and check if they find where the rest went.

## 6. The Other Fixes

| # | Fix |
|---|---|
| 1 | Try again by itself. If it still fails, uncheck it, and say so in the row |
| 2 | Real checkboxes, in a `Tab` order that follows the row: checkbox, title, edit, priority, date, person |
| 3 | After the first press, ignore the next ones and say "Saving…" |
| 4 | Delete at once, with "Undo" until they do something else, and a trash for 30 days |
| 5 | A line where the task will land, and a menu with "Move up", "Move down" and "Move to…" |
| 7 | Edit in the list. The full spec is in `feature-spec-walkthrough.md` |
| 8 | "No tasks yet. Add the first one", with the button |

## 7. How to Know if It Worked

Decide it now, with today's numbers as the comparison:

- Pairs of identical tasks created within a few seconds
- Changes that fail to save, and how many people were told
- Tasks restored after deleting. Some are expected: it means that undo is useful
- Whether people can add a task for Alex without help, in five sessions

## What Made the Difference

- Doing the task instead of looking at the screen
- Breaking things on purpose. Three of the most serious findings came from there
- Rating by harm, and not by what people complain about most
- Saying what we assumed
