# Map Template

The code of a page. Copy it into a new `.html` file, and follow the comment inside it.

```html
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>[Title]</title>
<style>
  :root { color-scheme: light dark; --bg: #fff; --soft: #f4f4f2; --text: #1c1c1a; --muted: #595955; --line: #c9c9c4; --key: #8a3b00; }
  @media (prefers-color-scheme: dark) { :root { --bg: #171716; --soft: #232321; --text: #eeeeea; --muted: #b3b3ac; --line: #4a4a46; --key: #ffb27a; } }
  * { box-sizing: border-box; }
  body { margin: 0; padding: 2rem clamp(1rem, 4vw, 3rem); background: var(--bg); color: var(--text); font: 1rem/1.5 system-ui, sans-serif; }
  h1 { margin: 0 0 .5rem; font-size: 1.75rem; line-height: 1.2; }
  h2 { margin: 2.5rem 0 .5rem; font-size: 1.25rem; }
  p, ul, ol { max-width: 45rem; }
  .meta, caption { color: var(--muted); }
  .scroll { overflow-x: auto; }
  .scroll:focus-visible { outline: 3px solid var(--key); outline-offset: 3px; }
  table { width: 100%; border-collapse: collapse; font-size: .875rem; line-height: 1.45; }
  caption { padding: 0 0 .75rem; text-align: left; }
  th, td { padding: .625rem .75rem; border: 1px solid var(--line); text-align: left; vertical-align: top; }
  td { min-width: 10rem; }
  thead th { background: var(--soft); font-size: 1rem; }
  tbody th { width: 8rem; min-width: 7rem; background: var(--soft); }
  td p { margin: 0 0 .5rem; }
  td p:last-child { margin: 0; }
  .src { color: var(--muted); white-space: nowrap; }
  .guess { font-weight: 700; font-style: italic; }
  .gap { color: var(--muted); font-style: italic; }
  .key { display: block; margin-bottom: .25rem; color: var(--key); }
  .boundary td { padding: .25rem .75rem; border-block: 2px dashed var(--muted); color: var(--muted); }
  @media print {
    @page { size: A4 landscape; margin: 10mm; }
    :root { --bg: #fff; --soft: #f4f4f2; --text: #000; --muted: #444; --line: #999; --key: #8a3b00; }
    body { padding: 0; font-size: 9pt; }
    table { font-size: 7.5pt; } th, td { padding: 1.2mm 1.5mm; } td { min-width: 0; } tbody th { width: 20mm; min-width: 0; }
    thead th { font-size: 8pt; } .scroll { overflow: visible; } tr, li { break-inside: avoid; } h2 { margin: 1.25rem 0 .25rem; break-after: avoid; } .new-page { break-before: page; margin-top: 0; }
  }
</style>
</head>
<body>
<!--
  A map to share or print. Copy this file, then:
  1. Replace everything in [square brackets].
  2. Delete the table you don't need. "Behind the scenes" is a service blueprint.
  3. For each stage, keep one <th scope="col"> and one <td> in every row. In a blueprint, set the colspan of each line to the number of columns, plus one.
  4. Keep a source on every item, and leave gaps as "We don't know".
  5. Delete this comment.
-->
<main>
<h1>[Journey map: who and what]</h1>
<p>[Who] wants to [goal], from [first event] to [last event], so we can decide [decision].</p>
<p class="meta">[Today or Future] · [6 interviews in March, or Not researched] · [Date] · Next review [date]</p>
<p>Letters and numbers in parentheses show where something comes from: P for customers, S for staff. “Guess” means nobody has checked it.</p>

<h2>What we learned</h2>
<p>[Two or three sentences, with the most important problem first.]</p>

<h2 class="new-page">The journey</h2>
<div class="scroll" tabindex="0" role="region" aria-labelledby="journey">
<table>
  <caption id="journey">What people do and what happens to them, stage by stage. Numbers after a problem show how bad it is, from 1 to 4.</caption>
  <thead>
    <tr>
      <td></td>
      <th scope="col">[Stage 1]</th>
      <th scope="col">[Stage 2]</th>
      <th scope="col">[Stage 3]</th>
      <th scope="col">[Stage 4]</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th scope="row">Goal</th>
      <td><p>“[In their words]” <span class="src">(P1)</span></p></td>
      <td class="gap">We don’t know</td>
      <td class="gap">We don’t know</td>
      <td class="gap">We don’t know</td>
    </tr>
    <tr>
      <th scope="row">What they do</th>
      <td><p>[Verb first] <span class="src">(P1, P2)</span></p></td>
      <td><p>[Verb first] <span class="src guess">(Guess)</span></p></td>
      <td class="gap">We don’t know</td>
      <td class="gap">We don’t know</td>
    </tr>
    <tr>
      <th scope="row">Where</th>
      <td><p>[Channel or place]</p></td>
      <td class="gap">We don’t know</td>
      <td class="gap">We don’t know</td>
      <td class="gap">We don’t know</td>
    </tr>
    <tr>
      <th scope="row">What they expect</th>
      <td class="gap">We don’t know</td>
      <td class="gap">We don’t know</td>
      <td class="gap">We don’t know</td>
      <td class="gap">We don’t know</td>
    </tr>
    <tr>
      <th scope="row">What they think and feel</th>
      <td><p>“[Quote]” <span class="src">(P1)</span></p></td>
      <td class="gap">We don’t know</td>
      <td class="gap">We don’t know</td>
      <td class="gap">We don’t know</td>
    </tr>
    <tr>
      <th scope="row">Problems</th>
      <td><p><strong class="key">Moment that matters</strong>[What got in the way] · [3] <span class="src">(P1, P4)</span></p></td>
      <td class="gap">None yet</td>
      <td class="gap">None yet</td>
      <td class="gap">None yet</td>
    </tr>
    <tr>
      <th scope="row">What works</th>
      <td class="gap">None yet</td>
      <td class="gap">None yet</td>
      <td class="gap">None yet</td>
      <td class="gap">None yet</td>
    </tr>
    <tr>
      <th scope="row">Ideas</th>
      <td><p>[Verb first. Not a finding]</p></td>
      <td class="gap">None yet</td>
      <td class="gap">None yet</td>
      <td class="gap">None yet</td>
    </tr>
  </tbody>
</table>
</div>

<h2 class="new-page">Behind the scenes</h2>
<div class="scroll" tabindex="0" role="region" aria-labelledby="blueprint">
<table>
  <caption id="blueprint">What the organization does at each step.</caption>
  <thead>
    <tr>
      <td></td>
      <th scope="col">[Step 1]</th>
      <th scope="col">[Step 2]</th>
      <th scope="col">[Step 3]</th>
      <th scope="col">[Step 4]</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th scope="row">What they see</th>
      <td><p>[Message, sign, screen] <span class="src">(P1)</span></p></td>
      <td class="gap">We don’t know</td>
      <td class="gap">We don’t know</td>
      <td class="gap">We don’t know</td>
    </tr>
    <tr>
      <th scope="row">What they do</th>
      <td><p>[Customer’s step] <span class="src">(P1)</span></p></td>
      <td class="gap">We don’t know</td>
      <td class="gap">We don’t know</td>
      <td class="gap">We don’t know</td>
    </tr>
    <tr class="boundary"><td colspan="5">Line of interaction</td></tr>
    <tr>
      <th scope="row">What we do in front of them</th>
      <td><p>[ … ] <span class="src">(S1)</span></p></td>
      <td class="gap">We don’t know</td>
      <td class="gap">We don’t know</td>
      <td class="gap">We don’t know</td>
    </tr>
    <tr class="boundary"><td colspan="5">Line of visibility</td></tr>
    <tr>
      <th scope="row">What we do out of sight</th>
      <td><p>[ … ] <span class="src">(S2)</span></p></td>
      <td class="gap">We don’t know</td>
      <td class="gap">We don’t know</td>
      <td class="gap">We don’t know</td>
    </tr>
    <tr class="boundary"><td colspan="5">Line of internal interaction</td></tr>
    <tr>
      <th scope="row">What it depends on</th>
      <td><p>[System, supplier, rule] <span class="src">(S1)</span></p></td>
      <td class="gap">We don’t know</td>
      <td class="gap">We don’t know</td>
      <td class="gap">We don’t know</td>
    </tr>
  </tbody>
</table>
</div>

<h2>What to change</h2>
<ol>
  <li><strong>[Change].</strong> [The problem it fixes, for how many people.] Owner: [role]. Measure: [number, and where it is now].</li>
</ol>

<h2>What we don’t know</h2>
<ul>
  <li>[Gap, and how to find out]</li>
</ul>
</main>
</body>
</html>
```
