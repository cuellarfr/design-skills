# A Favorites Button

From the idea to a tested button, with Saffer's four parts. The recipe site is made up, but the button works: open `favorite-button.html` and try it with a slow or failing connection.

## 1. The Purpose

> Keep a recipe to find it later.

It's one thing, on or off. If people could also choose a folder, it would be a feature, and need a feature spec.

## 2. Trigger

A button with a heart and the word "Favorite", on the recipe.

| Decision | Why |
|---|---|
| **A word next to the heart** | A heart alone could mean "like", which others can see |
| **The heart is empty or full** | The state is clear before pressing, and not only from its color |
| **At least 44px high** | Easy to press on a phone |
| **The word doesn't change** | It's a toggle: `aria-pressed` says if it's on. Changing the word too would say "Unfavorite, pressed", and nobody knows what that means |

**If they aren't signed in,** the button still works. It asks them to sign in, and then saves the recipe they chose. A gray button would only say no.

## 3. Rules

1. The heart changes at once, without waiting for the server
2. The choice is saved in the background
3. One request at a time. If someone presses several times, only the last choice counts
4. If saving fails, the heart goes back, and a message says so

**Why change it before it's saved?** It's small, it almost always works, and a mistake costs nothing. For a payment, the answer would be the opposite.

| What if… | Then |
|---|---|
| They press five times quickly | The result matches what they see |
| It takes over a second | "Saving…" |
| It fails | "We couldn't save this favorite." · Try again |
| They leave before it's saved | It's still sent, if possible. If not, the recipe isn't marked next time |
| The recipe was deleted | It stays in Favorites as "No longer available", so it doesn't vanish without a reason |

The last two aren't in the demo. They need a real server.

## 4. Feedback

| Moment | What people get |
|---|---|
| **Press** | The background gets darker |
| **On** | The heart fills, and grows a little in 200 ms |
| **Off** | The heart empties. No animation |
| **Failed** | The heart goes back. The message stays there until they try again or press the button |

- **No message when it works.** The full heart already says it. A screen reader says that the button is pressed, so another announcement would repeat it
- **No sound.** It happens too often
- **With reduced motion,** the heart fills without growing

## 5. Loops and Modes

- **First time:** "Find it later in Favorites." Only once
- **It doesn't try again alone.** People can see that it failed, and decide
- **No modes**

## 6. States

```mermaid
stateDiagram-v2
  state "Not a favorite" as Off
  state "On, saving" as SavingOn
  state "Favorite" as On
  state "Off, saving" as SavingOff
  [*] --> Off
  Off --> SavingOn: Press
  SavingOn --> On: Saved
  SavingOn --> Off: Failed, with a message
  On --> SavingOff: Press
  SavingOff --> Off: Saved
  SavingOff --> On: Failed, with a message
```

**What the diagram made us ask:** what if someone presses while it's saving? That's how rule 3 appeared.

## 7. Test

Tested in Chromium, with the keyboard, the mouse and axe:

| Test | Result |
|---|---|
| `Space` on the button | On at once. Saved after 0.2 seconds |
| Five quick presses | On. One request, and the server agrees |
| Four quick presses | Off. Two requests, and the server agrees |
| Slow connection | "Saving…" after a second |
| Failing connection | The heart goes back, with a message and "Try again" |
| "Try again" with the keyboard | It's saved, and focus moves to the favorites button, because "Try again" disappears |
| Removing it fails | The heart fills again, and the message says it couldn't be removed |
| Reduced motion | No animation |
| axe, in three states | No violations |

**Not tested:** screen readers, a real phone, and whether people understand that "Favorite" is private.

## What Made the Difference

- The difficult part wasn't the animation. It was pressing twice
- Each "what if" became a rule before anyone wrote code
- Not showing a message was also a decision
