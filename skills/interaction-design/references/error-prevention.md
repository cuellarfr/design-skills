# Preventing Mistakes and Recovering

Validation, error messages, undo, empty and loading states, and what to do when something breaks.

## First, What Kind of Mistake?

| Kind | What happened | Help with |
|---|---|---|
| **Slip** | They knew what to do, but pressed the wrong thing | Space between buttons, defaults, undo |
| **Mistake** | They understood it differently | Clearer words, examples, a preview |
| **The system failed** | It isn't theirs | Try again, keep their work, say so |

A confirmation doesn't stop slips. People press "OK" out of habit.

## Validation

| Moment | Do |
|---|---|
| **While typing the first time** | Nothing wrong yet. Show help such as "12 of 200" or which password rules are met |
| **On leaving the field** | Check it, if there's something in it. Don't complain about an empty field people only passed through |
| **While fixing an error** | Check on every key. Remove the message as soon as it's right |
| **On sending** | Check everything. Go to the first error, or to a summary if there are several |

- Put the message next to the field, in words and not only in red
- Keep everything they typed
- Accept spaces, dashes and capital letters, and clean them up in the code
- **Warn, don't block, when you aren't sure:** "Did you mean gmail.com?"

## Error Messages

Say what happened, and what to do now. The reason helps if it changes what they'd do.

| Before | After |
|---|---|
| Invalid input | Enter a number between 1 and 100 |
| Error 422 | We couldn't save this. The end date is before the start date |
| Something went wrong | We can't reach the server. Your text is saved on this device. We'll try again in a minute |
| You entered a wrong password | That email and password don't match. Try again, or reset your password |

- Don't blame people, and don't joke
- If you don't know what happened, say that, and what's safe: "We don't know if the payment worked. Check your email before you try again"
- Give a code only for support, after the explanation

**Where:** next to what failed, until it's solved. Not in a message that disappears.

## Undo or Confirm

| Ask yourself | If yes |
|---|---|
| Can we bring it back completely? | Do it, and offer undo |
| Has something already left, such as an email or a payment? | Undo won't work. Wait a few seconds before sending, or confirm |
| Does it affect other people? | Confirm, and say who and how |
| Is it serious and permanent? | Confirm with effort: type the name. Consider keeping it for some days |

**Example: removing someone from a team.** They lose access at once, and may be working right now. Confirm: "Remove Ana? They'll lose access to 14 projects. You can invite them again." Being able to invite someone back isn't the same as undo.

### Kinds of Undo

| Kind | Good for |
|---|---|
| **A message with "Undo"** | The last thing they did. Keep it until they close it or do something else |
| **`Cmd` or `Ctrl` + `Z`** | Editing. It goes back several steps |
| **Trash** | Deleted items. Say how long they stay |
| **History** | Documents and settings, above all with several people |
| **A short delay** | Sending: "Sending… Cancel" |

**Use at least one that doesn't depend on being fast.** A message plus a trash is a good pair.

### A Good Confirmation

1. Ask about the action: "Delete 23 photos?"
2. Say what will be lost, and for whom
3. Name the buttons by what they do: "Delete photos", "Keep them"
4. Don't put focus on the dangerous one

## Empty States

| Why it's empty | Say |
|---|---|
| **First time** | What will be here, and how to begin: "Add your first recipe" |
| **They finished** | That it's done. Don't push them to do more |
| **Nothing matches** | What they searched for, and how to widen it |
| **It couldn't load** | That it failed. Never show it as empty: people will think they lost everything |
| **No access** | Who can give it |

One main action. A drawing is optional.

## Loading

| Expected time | Show |
|---|---|
| **Under 1 s** | Nothing. An indicator that flashes makes it feel worse |
| **1 to 10 s, a whole screen** | A skeleton with the shape of the content |
| **1 to 10 s, one part** | A spinner there. In a button, keep its text: "Saving…" |
| **Over 10 s** | Progress, what it's doing, and a way to cancel or leave |

You often don't know the time. Wait about a second before showing an indicator, and then keep it long enough to be seen.

- "Photo 3 of 7" is better than a percentage
- Don't invent progress. If you don't know, say what's happening
- Show what's ready, instead of waiting for everything
- Don't move what people are already reading

## When Something Breaks

**No connection**
1. Keep what they did on the device, and say so
2. Try again by yourself, waiting longer each time
3. Say when it's saved. If it can't be, let them copy it

**It isn't clear if it worked**
Don't repeat a payment or an order automatically. Check first. Developers can send an ID with each request, so the same one isn't done twice.

**Signed out**
1. Ask them to sign in again without leaving the page
2. Return them to the same place, with their text
3. If there's a time limit for security, warn before it ends

**Two people changed the same thing**
1. Never replace someone's work silently
2. Say who changed what, and when
3. Let them keep one, or both

**Only part of it worked**
Say how many did and which didn't, and let them try again with only those.
