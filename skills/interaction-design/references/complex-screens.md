# Complex Screens

Filters, search, tables, bulk actions, long forms and dialogs. Most of it draws on Vitaly Friedman's work on complex interfaces, and the advice on forms also on Luke Wroblewski's Web Form Design. The numbers are places to start. Check them with your own users.

**Complex isn't the same as bad.** People who do a job every day may need forty columns. Find out what they use before you remove it, because a screen that looks messy may support a routine you don't know.

## Filters

People see search, filters and sorting as one activity: "show me less". Design them together.

- **Expect several filters, not one.** Don't close the panel or block the screen after each choice
- **Show how many results there are** while they choose: "Show 42 results"
- **Keep active filters visible,** each with a way to remove it, plus "Clear all"
- **Show the most used ones directly.** Put the rest behind "All filters"
- **Avoid dead ends.** Show the number next to each option, or say that it would give none
- **Remember them** when people open a result and go back, and put them in the address so they can be shared

| Apply | When |
|---|---|
| **At once** | Results are fast, and people can see them change |
| **With a button** | Results are slow, or the filters cover the screen, as on a phone |

**No results:** say which filters are on, and offer to remove the last one. Don't clear them all.

## Sorting

- Put it above the list, and show what's selected
- Use words: "Newest first", not "Date DESC"
- Choose a default that helps. Alphabetical only does if people know the name
- For ratings, take the number of reviews into account. One 5-star review isn't better than 400 with an average of 4.8

## Search

- Suggest while people type, and work with arrow keys, `Enter` and `Escape`
- Show recent searches when the field is empty, and let people delete them
- Accept typing mistakes and other words for the same thing
- Keep the words in the field on the results page

## Long Lists

| Pattern | Good for | Problem |
|---|---|---|
| **Pages** | Finding something again, comparing | More clicks |
| **"Load more"** | Browsing, with control | Needs a way back to the same place |
| **Endless scrolling** | Browsing without a goal | Nobody reaches the footer, and it's easy to get lost |

"Load more" is a good default. Whatever you choose, going back should return people to the same place.

## Tables

**Start with the task:** find a row, compare, edit, or act on many. Each needs something different.

- Text to the left, numbers to the right, with the same decimals
- Keep headings and the first column visible while scrolling
- Show the whole text somewhere when it's cut off, and not only on hover
- Let people choose columns, and remember it
- **An empty cell is a question.** Is it zero, unknown, or not applicable? Say which
- **Put errors in the row,** not in a message in the corner

**On a phone,** don't shrink it. Choose by task: a list with the two or three details that matter, a card for each row, or sideways scrolling with the first column fixed if people have to compare.

**Keyboard:** a table to read only needs `Tab` for its controls. A table to edit like a spreadsheet needs arrow keys, and is much more work. Follow the [grid pattern](https://www.w3.org/WAI/ARIA/apg/patterns/grid/) completely, or use a tested component.

### Edit in Place or Somewhere Else?

| Edit | When |
|---|---|
| **In the cell** | One simple value |
| **In a panel beside the table** | Several values, and the table still helps |
| **On its own page** | Many values, or work that takes time |

## Bulk Actions

1. **Select.** Checkboxes, and a clear number: "12 selected"
2. **Be exact about "all".** "All 25 on this page" isn't "all 1,340 results". Offer both, in words
3. **Act.** Show the actions once something is selected. If one doesn't apply to some items, say to how many
4. **Preview** when it's serious: "Change the owner of 340 files to Ana?"
5. **Report honestly.** "318 moved. 22 couldn't be moved because they're locked." · See the 22 · Try again
6. **Undo everything at once**

Keep the selection when people change pages or filters, or say that it was lost.

## Hidden, Disabled or Read-Only

| Choose | When | Remember |
|---|---|---|
| **Hidden** | They'll never have access, or it would confuse them | They can't ask for what they don't know exists |
| **Read-only** | They can see and copy it, but not change it | Don't make it look like a field that's broken |
| **Disabled** | It will be available after they do something | Say what, next to it. Not only in a tooltip |

## Long Forms

- **Remove questions first.** For each one, ask who uses the answer
- One column, with the label above the field
- Mark the exceptions: if most fields are required, write "optional" on the others
- Make the width suggest the answer: short for a postcode, long for an address
- Split it into pages if the topics are different, and save after each one
- **For a process with many parts,** a list of tasks, each with its status, works better than "Step 3 of 14". People can do them in the order they want
- For a date people know by heart, such as their birthday, let them type it. Use a calendar for choosing a day
- Name the button after what it does: "Send application". Don't put "Clear form" next to it
- Let people review before sending something important

## Dialogs

A dialog stops everything. Use one when stopping is useful.

| Good reasons | Bad reasons |
|---|---|
| Confirming something serious | Newsletters and announcements |
| A short task they asked for | Error messages |
| Something that needs an answer to continue | Another dialog on top |

- **Name the buttons by what they do:** "Leave" and "Stay", not "OK" and "Cancel"
- **An X is ambiguous** when something changed. Save it, or ask
- If people need to see what's behind, use a panel instead
- If it needs scrolling or steps, use a page

## Check

- [ ] Someone who does this job explained how they work
- [ ] Tried with no rows, one, and as many as there really are
- [ ] Tried with the longest real text
- [ ] The Back button returns to the same filters, sorting and place
- [ ] It works with a keyboard and on a phone
