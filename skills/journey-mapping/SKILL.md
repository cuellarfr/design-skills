---
name: journey-mapping
description: Turn research into customer journey maps, service blueprints, experience maps and empathy maps, and help a team act on them. Use when asked to map a customer journey, show what happens behind the scenes of a service, find where people struggle across several channels, plan a future experience, review an existing map, or run a workshop around one. Produces a table with evidence for every cell, and an HTML version to share or print.
---

# Journey Mapping

Help teams see an experience the way the people in it do, and decide what to change. This skill draws on:

- **Jim Kalbach** (Mapping Experiences) for the process, the parts of a map and workshops
- **Andy Polaine, Lavrans Løvlie and Ben Reason** (Service Design) for services over time
- **G. Lynn Shostack** for service blueprints
- **Dave Gray** for empathy maps, and **Indi Young** (Mental Models) for mental model diagrams

A map is worth making only if it helps a team decide something. If nobody will use it, write down the findings instead.

---

## What an Agent Can and Can't Do

| You can | You can't |
|---|---|
| Help choose the map and its scope | Know what people did or felt without data |
| Pull steps, quotes and problems out of transcripts, tickets and analytics | Fill an empty cell with something that sounds right |
| Build the table, the HTML page and the diagrams | See what happens behind the counter. Staff have to tell you |
| Show where the evidence is thin | Replace the conversation the map is for |

## Rules for Evidence

Maps look finished, so people believe them. A guess in a neat box is easily taken for a fact.

1. **Every cell has a source.** Use one of these:
   - **People:** `P1, P4` for customers, `S2` for staff
   - **Data:** where it came from and its date, such as `Analytics, March`
   - **Guess:** what the team believes and hasn't checked
2. **Leave gaps empty.** Write "We don't know" instead of something plausible, or "None yet" if nobody mentioned a problem or an idea. Gaps show what to find out next
3. **Never invent quotes, feelings, counts or participants**
4. **Only write a feeling if someone said it or showed it.** "Annoyed" needs a quote, or an action such as giving up
5. **Count people:** "2 of 6", not "33%" or "many users"
6. **Keep IDs instead of names,** and leave out details that identify someone. The map will be shared

**No research yet?** You can still make a map from what the team believes. Mark every cell as a guess, put "Not researched" in the title, and use it to choose what to check. For planning research, use the `ux-research` skill if it's installed.

---

## Choose the Map

Start with what the team has to decide.

| The team is asking | Map |
|---|---|
| "Where do our customers struggle, from start to finish?" | **Journey map** |
| "Why does this keep going wrong on our side?" | **Service blueprint** |
| "How do people do this today, with or without us?" | **Experience map** |
| "What did we learn about these people?", needed today | **Empathy map** |
| "How do people think about this whole subject?" | Mental model diagram |
| "Who's involved, and what do they exchange?" | Ecosystem map |

If a journey map shows a problem you can't explain, make a blueprint of that part.

**Not a map:**
- **The path through some screens** is a user flow. Use the `interaction-design` skill if it's installed
- **What to build first** is a story map. Use the `ux-strategy` skill if it's installed

The last three rows are covered in `references/other-maps.md`, with experience maps. For worked choices, see `examples/diagram-selection-scenarios.md`.

---

## The Process

1. **Scope.** One kind of person, one goal, a start and an end
2. **Gather.** Use what exists first, then fill the gaps
3. **Draft.** Build the table, with a source in every cell
4. **Check.** With customers, and with the staff who do the work
5. **Use.** Choose what to change, who does it, and how you'll know
6. **Update.** After a big change, or at least every six months

Ask the team only what you can't find out: what they'll decide, who the map is about, and what evidence you can see.

---

## 1. Scope

Write one sentence:

> **[Who]** wants to **[goal]**, from **[first event]** to **[last event]**, so we can decide **[decision]**.

**Before:** "The customer journey for our shop."
**After:** "People who ride to work want their bike repaired, from noticing the problem to riding again, so we can choose what to fix before spring."

- Start before people reach you, and end after they leave. Problems often begin or show up there
- If two groups take different steps, make two maps
- Include what happens outside your product: phone calls, paper, other people

---

## 2. Gather

| Source | What it's good for |
|---|---|
| Interviews about the last time | Steps, reasons, feelings, quotes |
| Support tickets and calls | Problems, in people's own words. They leave out people who never complained |
| Analytics | Where people stop, and how many |
| Staff who deal with customers | What happens behind the scenes, and workarounds |
| Going through it yourself | Every screen, email, sign and form. You know too much to judge the feelings |

**A reasonable first version:** interviews with five or more people, including some who gave up, plus analytics and tickets.

**Ask staff separately.** Managers describe how it should work. The people doing it know how it does.

---

## 3. Draft

Build a Markdown table first. It's easy to check and correct. These are the rows:

| Row | How to write it | Example |
|---|---|---|
| **Goal** | What they want at this stage, in their words | "Get it fixed without losing a week" |
| **What they do** | Start with a verb | "Calls to ask how long it takes" |
| **Where** | The channel or place | "Phone, counter, text message" |
| **What they expect** | What they thought would happen | "Two or three days" |
| **What they think and feel** | Quotes, or a word backed by one | "I checked my email every evening" |
| **Problems** | What got in the way, and for how many | "Not told it was ready (P1, P3)" |
| **Ideas** | Start with a verb. Label these as ideas | "Text people as soon as it's done" |

- **Four to seven stages,** named for what the person is doing: "Wait for news", not "Service delivery"
- **Add an owner** for each stage once the team is involved
- **Keep each cell short.** Two or three lines. Put the detail in notes below

**Problems and ideas are different.** "No reminder email" is an idea in disguise. "People forgot the date" is the problem.

**The emotional line is optional.** It looks precise, but it's usually one person's opinion of how others felt. Use words and quotes instead. Draw a line only if participants rated each stage themselves, and show how many did.

Details in `references/customer-journey-maps.md`. Use `templates/customer-journey-map-template.md`.

---

## 4. Show What's Behind It

A service blueprint takes some steps of the journey and adds what the organization does.

| Lane | What goes in it |
|---|---|
| **What they see** | Screens, messages, receipts, signs |
| **What they do** | The customer's steps |
| *Line of interaction* | |
| **What we do in front of them** | Staff and systems the customer deals with |
| *Line of visibility* | |
| **What we do out of sight** | Work that makes the step possible |
| *Line of internal interaction* | |
| **What it depends on** | Systems, suppliers, policies |

- Start from the customer's steps, never from the org chart
- Follow each problem down through the lanes until you reach the cause
- Look closely where work passes from one person or system to another
- Show what happens when things go wrong, not only when they go well

Details in `references/service-blueprints.md`. Use `templates/service-blueprint-template.md`.

---

## 5. Give It a Shape

| You need | Make |
|---|---|
| To draft, review or keep it in a repository | A Markdown table |
| To share it, present it or print it | The HTML page in `templates/map-template.html` |
| Boxes and arrows, such as an ecosystem map | Mermaid |
| To edit it together with a team | A FigJam or Miro board, if you're connected to one |

**Don't use Mermaid's `journey` diagram for a journey map.** It only shows steps with a score from 1 to 5. There's no room for quotes, problems or sources, and the scores are usually made up.

Whatever the shape, show the scope, the date, who took part and what's a guess. Don't use color alone to mean anything.

More in `references/building-maps.md`. A finished page is in `examples/bike-repair-map.html`.

---

## 6. Find What Matters

**Moments that matter** are the few points where people decide to stay, leave or trust you. Mark two or three. Look for:
- where people gave up, or nearly did
- where what happened was far from what they expected, for better or worse
- the first contact, the end, and any moment when something goes wrong

**Fixing a mistake well helps,** but don't plan on it making people more loyal than if nothing had gone wrong. Studies disagree about that.

**Rate problems** with the same scale as `ux-research` and `design-critique`:

| Score | Meaning |
|---|---|
| **4** | People can't finish, or lose data or money they can't get back |
| **3** | People struggle, make mistakes or give up |
| **2** | People are slowed down but manage |
| **1** | Noticed, with no effect |

| Priority | What goes here |
|---|---|
| **Now** | Any 4. Any 3 that two or more people had |
| **Next** | A 3 that one person had. Any 2 that two or more people had |
| **Later** | A 2 that one person had. Any 1 |

Then adjust for effort, and say when you did. Don't multiply scores together. It makes opinions look like measurements.

**Also mark what works,** so nobody breaks it by accident.

---

## 7. Today and Tomorrow

- **Improving something that exists?** Map today first. Otherwise you'll plan changes to a service that only exists in your head
- **Creating something new?** Map how people manage without it, using an experience map. Then draw the future

**For a future map,** use the same stages and rows, so people can compare. Mark what changes, and mark all of it as a guess until it's tested. For each change, write what would have to be true and the smallest way to test it.

**Measure before you change anything.** Choose one number for each problem, such as "repairs collected within a day of being ready". Without a starting point, you can't tell if it got better.

---

## What to Hand Over

1. **What we learned,** in two or three sentences
2. **The map**
3. **The two or three moments that matter,** with evidence
4. **What to change,** in order, with an owner and a measure for each
5. **What we don't know,** including who wasn't in the research

**Before:** "Customers feel frustrated during the waiting phase."
**After:** "2 of the 5 people who left a bike weren't told it was ready (P1, P3). The mechanic sends the message by hand, and doesn't get to it on busy days (S2). Send it automatically when the job is closed."

To work through a map with a team, see `references/alignment-workshops.md`.

---

## Reviewing Someone's Map

Stop at the first serious problem:

1. What decision is it for?
2. Which parts come from research, and which are guesses? Can you tell?
3. Is it one kind of person, with a clear start and end?
4. Are the stages the person's, or the company's?
5. Does it include people who gave up, and things that happen outside the product?
6. Does each problem lead to something someone will do?

---

## Common Mistakes

| Mistake | Instead |
|---|---|
| Mapping what should happen | Map what happened, to people you can point to |
| Filling every cell | Leave gaps, and list them as questions |
| Averaging several kinds of people | One map for each, or pick the one that matters now |
| Naming stages after departments | Name them after what the person is doing |
| Stopping at the screen | Include calls, paper, places and other people |
| Making it beautiful first | Check the content first |
| Presenting it once | Give each problem an owner and a date to review |

---

## Files

**References**
- `references/customer-journey-maps.md`: each row in detail, finding stages, checking the map, and future maps
- `references/service-blueprints.md`: the lanes, building one with staff, finding causes, testing and measuring a service
- `references/other-maps.md`: experience maps, empathy maps, mental model diagrams and ecosystem maps
- `references/building-maps.md`: Markdown, HTML, Mermaid and whiteboards, and how to make a map accessible
- `references/alignment-workshops.md`: who to invite, a two-hour plan, remote sessions and what to do afterwards

**Templates**
- `templates/customer-journey-map-template.md`
- `templates/service-blueprint-template.md`
- `templates/empathy-map-template.md`
- `templates/map-template.html`: a page for a journey map or a blueprint, ready to print

**Examples**
- `examples/bike-repair-walkthrough.md`: from six interviews to a journey map, a blueprint and three changes
- `examples/bike-repair-map.html`: the same maps as a page to share
- `examples/diagram-selection-scenarios.md`: seven situations, with the map for each and why

## Related Skills

If they're installed, use `ux-research` to plan interviews and analyze them, `ux-strategy` to choose what to work on, and `interaction-design` to draw user flows and specify the solution.
