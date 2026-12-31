# Microinteractions

One small moment with one purpose: turning something on, saving, setting an alarm. The four parts come from Dan Saffer's Microinteractions.

## Trigger

What starts it: a person, or the system when something happens.

- **The more it's used, the easier it should be to see**
- **It always does the same thing**
- **It shows its state** before anyone touches it
- **It brings information forward:**

| Before | After |
|---|---|
| Sync | Synced 5 minutes ago |
| Download | Download (2.3 MB) |
| Filters | Filters (3) |
| Notifications | Notifications: only mentions |

**For the system:** what exactly starts it, how often can it happen, and how do people turn it off?

## Rules

Write them as short sentences before you design anything:

- [ ] What happens, in order
- [ ] What it already knows, so it doesn't ask
- [ ] What isn't allowed, and how people find out
- [ ] What happens if it's done twice, quickly
- [ ] What happens if it fails, or takes a long time
- [ ] When it ends
- [ ] What it remembers for next time

**Accept different ways of writing the same thing.** "Next Tuesday" is a date. Show how you understood it, so people can correct it.

**Prevent mistakes without blocking what's valid.** A list of countries works. A name field that rejects "O'Neill" doesn't.

## Feedback

| What happened | How strong |
|---|---|
| What they expected | Show it on the thing itself: the switch moves, the row appears |
| Something finished elsewhere | A quiet message, and a sign that stays |
| It didn't work | Text next to the problem, until it's fixed |
| They're about to lose something | Stop them, and say what |

- **The press itself needs an answer** within a tenth of a second, even if the result takes longer
- **Less, the more it's repeated.** What's charming once is annoying the fiftieth time
- **Don't say what they can see.** If the row disappeared, "Deleted" isn't needed. "Undo" is
- **Personality fits in success, not in problems.** Nobody wants a joke about their lost work

**Sound and vibration** only support what's visible. People turn them off, or can't notice them. Use sound for what needs attention when nobody's looking, and let people turn it off.

## Loops and Modes

**Loops** are what repeats: how many times it tries again, how often it refreshes, when it gives up. Always decide when it stops.

**Over time.** Brandon Schauer calls it the Long Wow: a product that keeps getting better for someone.

| When | Change |
|---|---|
| **First time** | One short hint, where it's needed |
| **After a while** | No hint. Remembers their choices |
| **Often** | Offer a shortcut |
| **After a long break** | Show what changed, and keep their things as they were |

Don't move things around by yourself because of how people use them. They remember where things were.

**Modes** make the same action do something else, such as "Select" in a photo app. They cause mistakes because people forget they're in one.

1. Try to do without it
2. If you can't, prefer one that only lasts while a key is held, or that ends after one use
3. If it stays on, make it impossible to miss, with a clear way out
4. Give people another way if holding a key is hard for them

## Check

- [ ] You can explain its purpose in one sentence
- [ ] Its state is clear without touching it
- [ ] It works when pressed twice, on a slow network, and when it fails
- [ ] It works with a keyboard, by touch, and without sound or color
- [ ] It doesn't stop people from doing the next thing
- [ ] It's still fine the hundredth time

Specify it with `templates/microinteraction-spec-template.md`.
