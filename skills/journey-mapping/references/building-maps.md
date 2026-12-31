# Building Maps

How to turn the content into something people can read, share and edit.

## Start With a Table

Write the map in Markdown first, whatever it'll become later. People can correct it, you can compare versions, and the sources stay next to the content.

```markdown
| | Book | Drop off | Wait |
|---|---|---|---|
| **What they do** | Calls to ask how long it takes (P4) | Explains the problem again (P3, P5) | Checks email every evening (P3) |
| **Problems** | Can't tell when it'll be ready (P4, P6) · 3 | Repeats what they typed (P3, P5) · 2 | Not told it's ready (P1, P3) · 3 |
```

With more than five stages, a Markdown table gets hard to read. Split it into two, or write one section for each stage, as in the template.

## The HTML Page

The page in `templates/map-template.html` is one file with no scripts, fonts or images to load. It opens in any browser, works offline, and prints with each table on its own landscape page.

1. Copy the page into a new `.html` file, and give it a clear name with the date
2. Replace everything in [square brackets]
3. Add or remove columns. Each stage needs one `<th scope="col">`, and one `<td>` in every row
4. For a blueprint, use the second table, with the three lines. Delete the table you don't need
5. Put the source in every cell: `<span class="src">(P1, P3)</span>`
6. For a guess, use `<span class="src guess">(Guess)</span>`. For a gap, use `<td class="gap">We don't know</td>`
7. Mark a moment that matters with `<strong class="key">Moment that matters</strong>`, so it's written and not only colored
8. Open it, and check it at a narrow width and in print preview

**Check before sharing:**
- [ ] No square brackets left
- [ ] Every row has the same number of cells
- [ ] The content matches the Markdown version
- [ ] No names or details that identify someone

If you can't write files, give the Markdown table, and say that it can be turned into a page.

## Mermaid

Many tools show Mermaid as a diagram, including GitHub. Use `flowchart` for ecosystem maps, handoffs and user flows.

- Label every arrow
- Use a solid arrow for what always happens, and a dashed one for what sometimes does
- Keep it under about 12 boxes
- Avoid colors, because they may not work in dark mode
- Check that it renders before you hand it over. If you can't, say so

**Not for journey maps or blueprints.** The `journey` diagram needs a score for each step and has no room for evidence. A blueprint made with `flowchart` becomes a tangle, because the lanes don't line up.

## Whiteboards

Use FigJam, Miro or another board when a team will edit the map together, and only if you're connected to it. Ask before you change a board that other people use.

- Put stages across and rows down, in the same order as the table
- One idea on each note, with the source on it
- Leave the Markdown version as the record. Boards get rearranged

Without a connection, give people the table to paste.

## Make It Readable

- **Few words.** If a cell needs a paragraph, move it to the notes
- **Same order everywhere,** so two maps can be compared
- **One emphasis:** the moments that matter. If everything stands out, nothing does
- **No emoji for feelings.** They look different on each device, and screen readers read out their names

## Make It Accessible

- Use a real table with headers for rows and columns, not a picture
- If you share an image, share the table too
- Don't rely on red and green. Write "Problem" or "Works well"
- Keep text at 4.5:1 contrast, and at least 14px on screen
- In a workshop, read the map aloud, and send it beforehand
