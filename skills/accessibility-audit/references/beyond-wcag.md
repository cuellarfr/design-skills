# Beyond WCAG

Good practice that helps many people but isn't a requirement, or is only AAA. Suggest it apart from the failures. Don't use a number here to say that something "fails".

It draws on Sarah Horton and Whitney Quesenbery (A Web for Everyone), Laura Kalbag (Accessibility for Everyone), Sheri Byrne-Haber (Giving a Damn About Accessibility) and Vitaly Friedman's class on accessible and inclusive patterns.

## Who It Helps

A barrier comes from how something was made. The same one can affect someone always, for a while, or at a given moment:

| Barrier | Always | For a while | Right now |
|---|---|---|---|
| Needs two hands | One arm | A broken wrist | Holding a baby |
| Needs sound | Deaf | An ear infection | On a loud train |
| Needs good sight | Low vision | Waiting for new glasses | In bright sun |
| Needs concentration | ADHD | A concussion | Three things at once |

This helps to explain why it matters. It doesn't mean that they're the same: someone with a broken wrist gets their hand back.

## Reading and Understanding

- Say the main thing first, in short sentences
- Use the words people use. Explain an abbreviation the first time
- Avoid idioms and jokes in instructions and errors
- Put instructions **before** the thing they explain
- Break long text up with headings that say something
- Align text to the start of the line. Don't justify it
- **Ask someone to read it.** A readability score counts syllables, and can't tell if people understand

## Forms

- **Labels above the field, always visible.** A label that shrinks and moves up is harder to read, and leaves little space for help
- Write "required" or "optional" as a word
- Accept what people type: spaces, dashes, capital letters. Clean it up in the code
- Put the error next to the field, and keep it there until it's fixed
- Let people save a long form and come back
- Offer a number field next to a slider

## Numbers

Some people have trouble with numbers all their life, and everyone does when they're tired.

- Group long numbers: 4421 8830 1290
- Let people paste, and type spaces
- Write "midnight" or "noon", not "12 AM"
- Write "6 hours 30 minutes", not "6.5 hours"
- Do the math for them: "You'll pay $42 today", not "$56 minus 25%"

## Movement and Surprise

- Don't start anything alone: video, sound, carousels
- Avoid parallax, and scrolling that goes in an unexpected direction
- Respect `prefers-reduced-motion`. Replace large movements with a fade, or nothing
- Don't open a pop-up before people have seen the page
- Make it obvious which option is selected. Two buttons with swapped colors don't say which one is on

## Menus and Messages

- Open menus with a click. Menus inside menus that open on hover close when the pointer slips
- Add text to icons
- **Don't make important messages disappear by themselves.** People may not have read them, and with magnification they may not have seen them
- Confirm what can't be undone, and offer undo for the rest
- Offer more than one way to get help. Some people can't call, and others can't write

## Color

- Choose colors that also differ in lightness. Check them in grayscale
- Red, green and brown can look alike. So can blue and purple, more so with age
- In charts, label the lines directly, and add shapes or a table

## Older Adults

Don't assume that they can't use technology, and don't strip everything away. Ages from 60 to 90 have little in common. What often helps: larger text and targets, no precise movements, enough time, a clear way back, and errors that don't sound like blame.

## Test With Disabled People

An audit finds barriers. People show whether it works.

1. **Include them in every study,** instead of one special study a year
2. **Three to five sessions** are a good start. Mix ways of using it: screen reader, magnification, keyboard or switch, voice control, captions, and trouble reading or concentrating
3. **Look for people who know their tools well.** Otherwise you can't tell if the problem is your page or the tool
4. **Let them use their own devices and settings,** at home if they prefer
5. **Ask what they need** to take part, and check that your forms, contracts and video calls work for them
6. **Ask about the task,** not their medical history
7. **Pay them** what you'd pay anyone else
8. **Invite the team to watch.** It convinces people better than a report

**Don't replace them** with a simulation, a blindfold or an invented persona. Pretending to be blind for five minutes shows how hard it is on the first day, not how skilled people do it.

## Make It Last

- **Design:** note heading levels, focus order, names and alt text in the design
- **Design system:** fix it there first, and test each component in every state
- **Build:** stop a release that has a severity 4 problem. If someone makes an exception, write down who and until when
- **Everything around it:** emails, PDFs, help pages, support and surveys
- **Feedback:** give people an accessible way to tell you about a barrier, and answer
- **Start imperfect.** Fixing one main task this month is better than a perfect plan for next year
