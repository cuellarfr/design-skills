# Other Maps

When a journey map isn't the right one. The same rules apply to all of them: every item has a source, and guesses are marked.

## Experience Map

What people go through to do something in their lives, with or without your product. Based on Jim Kalbach (Mapping Experiences).

| | Experience map | Journey map |
|---|---|---|
| **About** | An activity, such as "getting around the city by bike" | Your service, such as "getting a bike repaired at our shop" |
| **Your product** | One of many things people use, or missing | In most stages |
| **Use it** | Before you know what to build | When there's something to improve |

**Build it like a journey map,** with these differences:
- Ask about the activity, and don't mention your product: "Tell me about the last time your bike broke down"
- Add a row for **what they use**: tools, people, notes, habits, doing nothing
- Look for stages where people do a lot of work and nothing helps them

**What to do with it:** mark where you already help, where others do, and where nobody does. An empty space is a question, not an opportunity yet. Check that people care enough to change what they do. The `ux-strategy` skill covers that step, if it's installed.

---

## Empathy Map

One page about one kind of person, made in under an hour. Dave Gray created it at XPLANE.

| | What goes in | Source |
|---|---|---|
| **Says** | Exact quotes | Interviews, tickets |
| **Does** | What they did, including workarounds | Observation, stories, analytics |
| **Thinks** | What they told you went through their mind | Quotes. Anything else is a guess |
| **Feels** | What they said or showed they felt | Quotes and actions |

Then add what they're trying to get done, and what gets in the way.

**Think and Feel are where people make things up.** If you have a quote, add its ID. If you're reading between the lines, write "Guess", and the reason.

**Look for contradictions:** they say price matters most, but paid more for a faster repair. Write both, and ask about it next time.

**Use it** to share what you learned right after a round of interviews. It has no order or time, so it can't show where something goes wrong. It isn't a persona, and it isn't enough to choose what to build.

Use `templates/empathy-map-template.md`.

---

## Mental Model Diagram

How a group of people think about a whole subject, next to what you offer for each part. Created by Indi Young (Mental Models).

- **Top:** towers of what people do, think and believe, grouped into larger themes
- **Bottom:** your features and content, under the tower they help with
- **Gaps:** tall towers with nothing underneath

**Use it** when you're planning for years ahead, or organizing something large, such as a government website.

**Takes:** Young suggests at least four people for each segment, interviewed without a script and without talking about your product. With several segments, that's often weeks of work.

**Steps:**
1. Interview people about what they're trying to achieve, following whatever they bring up
2. Write each idea as a short sentence, starting with a verb, in their words
3. Group similar ones into towers, and towers into themes, from the bottom up
4. Put what you offer under each tower
5. Look at the gaps, and at features that aren't under anything

**A tall tower means more was said about it,** not that it matters more. Check before you treat it as a priority.

The `ux-research` skill covers this kind of interview and analysis, if it's installed.

---

## Ecosystem Map

Who and what is involved in a service, and what moves between them. It has no timeline.

**Use it** when there are several groups with different needs, such as buyers, sellers and couriers, or when a problem comes from somewhere you can't see.

**Steps:**
1. List people, organizations and systems
2. Draw an arrow for each thing that moves: money, information, goods, work. Label every arrow
3. Mark what each one gets, and what it costs them
4. Look for someone who gives a lot and gets little. That's often where a service breaks
5. Look for anything that everything depends on

Keep it under about 12 boxes. If it's larger, make one map for each question. Mermaid works well for this:

```mermaid
flowchart LR
  C[Customer] -->|Bike and description| S[Shop counter]
  S -->|Job card| M[Mechanic]
  M -->|Part order| P[Parts supplier]
  P -->|Part, 1 to 5 days| M
  M -.->|Text, when there's time| C
  C -->|Payment| S
```

The dashed arrow is the weak one. Everything else happens because someone needs it to. The text depends on a mechanic having a free minute.

---

## Using Several

Each one should answer a question the last one raised. A common order:

1. **Experience map,** to choose which part of people's lives to help with
2. **Journey map,** to see where your service lets them down
3. **Blueprint,** to find out why

Most teams need one. Don't make a set because it looks complete.
