# Microinteraction: [Name]

For one small interaction. For a screen or a flow, use `feature-spec-template.md`. Delete what doesn't apply.

**Status:** [Draft / Ready to build / Built] · **Date:** [Date]

**Purpose:** [One sentence, from the person's side]

## Trigger

**Starts with:** [What people do, or what the system notices]
**Where:** [Place]
**Shows before it's used:** [State, number or value]

| State | What people see |
|---|---|
| Default | |
| Hover and focus | |
| Pressed | |
| On, if it can be | |
| Not available, and why | |

## Rules

1. [What happens first]
2. [Then]
3. [When it ends]

**Doesn't ask, because it knows:** [Defaults]
**Remembers:** [What, and for how long]

| What if… | Then |
|---|---|
| It's pressed twice, quickly | |
| It takes over a second | |
| It fails | |
| They leave before it ends | |
| Someone else changed it | |
| They aren't signed in, or can't do it | |

## Feedback

| Moment | See | Hear or feel | Screen reader | Reduced motion |
|---|---|---|---|---|
| Pressed | | | | |
| It worked | | | | |
| It failed | [Exact words] | | | |

**Motion:** [What moves, how long, which curve. What happens if they press again halfway]

## Loops and Modes

**Repeats:** [How many times, how often, when it stops]
**First time:** [Hint, or nothing]
**After many times:** [What gets shorter or quieter]
**Modes:** [None, or how people know they're in one and get out]

## States

```mermaid
stateDiagram-v2
  [*] --> Off
  Off --> Saving: Press
  Saving --> On: It worked
  Saving --> Off: It failed
```

## Test

- [ ] Every row in "What if…"
- [ ] Keyboard, touch and mouse. Focus never disappears
- [ ] Clear without color, sound or motion
- [ ] Still fine after twenty times in a row

**Decisions still open:** [Question, and who decides]
