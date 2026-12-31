# States and Input

How to find every state, draw how they change, and make them work with keys, touch and different screens.

## Which States?

| For | Check |
|---|---|
| **A control** | Default, hover, focus, pressed, disabled, loading |
| **A field** | Empty, focused, filled, wrong, read-only |
| **Something you choose** | Off, on, mixed (some of the group are on) |
| **A list or table** | Loading, empty, one, many, no results, some selected, failed |
| **A screen** | First use, loading, normal, partly failed, offline, no permission |
| **Something being saved** | Not saved, saving, saved, failed |
| **Data that changes** | Current, updating, new data waiting, out of date |

**Three that people forget:** the second time someone presses, what happens if they leave halfway, and what they see when they come back.

Keep a record in `templates/state-inventory-template.md`.

## State Machines

Use one when the same action means different things at different times. For three states in a row, a sentence is enough.

1. **List the states.** Name each by what's true: "Saving", not "Step 2"
2. **List what can happen:** what people do, and what the system does
3. **Fill in a table with every combination**

| | Press Save | Edit | It worked | It failed |
|---|---|---|---|---|
| **Editing** | Go to Saving | Stay | Can't happen | Can't happen |
| **Saving** | Ignore | Keep it, and save again after | Go to Saved | Go to Failed |
| **Saved** | Ignore | Go to Editing | Can't happen | Can't happen |
| **Failed** | Go to Saving | Go to Editing | Can't happen | Can't happen |

The table shows what a drawing hides: every empty cell is a decision nobody made.

4. **Look for dead ends.** Every state needs a way out

**Things that change separately** go in separate diagrams. If the form can be saving while the connection is lost, don't create "saving-offline-menu-open".

**States inside states:** in a statechart, an idea from David Harel, "Signed in" can contain "Reading" and "Editing". Signing out then works from both, and you draw it once.

In Mermaid, use `stateDiagram-v2`. Render it before you hand it over.

## Content That Updates by Itself

News, messages, prices, dashboards: the page changes while someone is using it.

| What changes | Do |
|---|---|
| **A number or a status,** in the same place | Change it there. Nothing else moves |
| **New items,** and people are at the top and not using the list | Add them |
| **New items,** and people are further down, or have the focus in the list | Say that there are new ones, and wait until they ask |
| **Something they're editing** | Never overwrite it. Say that it changed, and show both versions |
| **Something that was removed** | Keep its place until they move on, and say it's gone |

**When an update fails:**

1. Keep the content, and say when it's from: "Couldn't update. News from 14:32"
2. Offer "Try again", and say if it will also try by itself
3. **Save the time of the last update that worked,** not of the last try. Otherwise old data counts as new
4. If only one part failed, say which

**Check these too:**

- **Relative times keep counting.** "5 min ago" is wrong ten minutes later
- **Focus:** if the control people are on disappears, move the focus somewhere near
- **Screen readers:** announce that there's something new with `role="status"`, not the whole list
- **Constant changes need a way to pause, hide or slow them down** (WCAG 2.2.2)
- **Storage can be full or blocked.** The page should work without its saved copy

**Before:** every 15 minutes, a news page shows a spinner, loads again, and people are back at the top.
**After:** the page stays still. A bar at the bottom says "New headlines" with a "Show" button.

**To test it,** scroll down, put the focus on a link, and wait for the update, or move the browser's clock forward. Try it with new data, the same data and a failure.

## Keyboard

| Key | Does |
|---|---|
| `Tab`, `Shift + Tab` | Next and previous control |
| `Enter` | Follows a link, presses a button, sends a form |
| `Space` | Presses a button, checks a box |
| Arrows | Move inside a group: tabs, menu, radio buttons |
| `Escape` | Closes what's on top, or cancels |

**Decide where focus goes after each action:**

| After | Focus goes to |
|---|---|
| Opening a dialog | Its first control, or its title if there's a lot to read |
| Closing it | What opened it |
| Deleting an item | The next one, or the title of the list if it was the last |
| Sending a form with errors | The first field with an error, or a summary |
| Adding an item | The new item, or stay in the field to add another |

- Follow the order in which people read
- Moving through a page with `Tab` never changes anything
- **Shortcuts:** don't take the ones from the browser or a screen reader. Single letters need a way to turn them off
- A toolbar can be one stop, with arrows inside. A normal list of links or buttons shouldn't

## Touch and Mouse

| Gesture | People expect | Always offer |
|---|---|---|
| **Tap** | Open, choose | |
| **Long press** | More options | A menu button |
| **Swipe on a row** | Quick actions | The same actions inside the item |
| **Pull down** | Refresh | A button, or update alone |
| **Pinch** | Zoom | + and − |

- **Targets:** at least 24 × 24px, and better 44 × 44px for touch
- **Show what will happen during the gesture,** and let people cancel by going back
- Don't use the edges of a phone's screen. They belong to the system
- Nothing important depends on hover. Touch screens don't have it

### Dragging

1. **Show that it moves:** a handle, not only a different cursor
2. **While dragging,** show where it will land
3. **`Escape` or dropping it outside** puts it back
4. **Offer two other ways:**
   - **Clicks or taps,** such as "Move up" and "Move down", or "Move to…". WCAG 2.2 requires a way without dragging (2.5.7)
   - **Keyboard.** The same buttons usually solve it
5. **Say the result:** "Milk, 2 of 6"

## Small Screens

Change how it works, not only how it looks:

| Large screen | Phone |
|---|---|
| Actions when pointing at a row | A menu in each row |
| List and detail side by side | List, then detail, and back to the same place |
| Selecting with `Shift` | A "Select" button |
| Dragging between columns | "Move to…" |
| A small pop-up | A panel from the bottom |

**Don't assume that small means touch, or large means mouse.** Laptops have touch screens, and tablets have keyboards. Support both at every size. Someone who zooms to 400% also gets the small layout.
