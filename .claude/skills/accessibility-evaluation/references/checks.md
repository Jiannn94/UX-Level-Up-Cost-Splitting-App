# Accessibility checks

WCAG 2.2 level A and AA, grouped by W3C's four principles and worded for design review. This is a working summary, not the full standard: many criteria have exceptions, so open the source before calling a close case a failure.

**Contents:** [Perceivable](#perceivable) · [Operable](#operable) · [Understandable](#understandable) · [Robust](#robust) · [Best practice](#best-practice) · [Sources](#sources)

**Seen in** tells you which inputs can answer the check: **V** = visible in a screenshot or mockup, **C** = needs code or a running page, **F** = can be judged from a written flow.

## Perceivable

| Criterion | Check | Seen in |
|---|---|---|
| 1.1.1 (A) Non-text content | Informative images, icons and charts have a text alternative that gives the same meaning; decorative ones are hidden from screen readers | C |
| 1.2.1 (A), 1.2.2 (A), 1.2.4 (AA) Audio and captions | Audio has a transcript. Video has accurate captions, not only automatic ones | V C F |
| 1.2.3 (A), 1.2.5 (AA) Audio description | Important visuals in video are also described | C F |
| 1.3.1 (A) Info and relationships | Headings, lists, groups, tables and form labels are marked up as such, not only styled | C |
| 1.3.2 (A) Meaningful sequence | Content makes sense when read in code order | C |
| 1.3.3 (A) Sensory characteristics | Instructions don't rely only on shape, position, size or sound ("tap the round button on the right") | V F |
| 1.3.4 (AA) Orientation | Works in portrait and landscape | C |
| 1.3.5 (AA) Identify input purpose | Fields about the user (name, email, phone) use `autocomplete` | C |
| 1.4.1 (A) Use of colour | Colour is never the only sign of meaning: errors, required fields, owes vs is owed, chart series, links inside text | V |
| 1.4.2 (A) Audio control | Sound that plays by itself for over 3 seconds can be paused, stopped or turned down | C F |
| 1.4.3 (AA) Contrast (minimum) | Text at least 4.5:1; large text (24px, or 18.66px bold) at least 3:1. Includes placeholders. Exempt: disabled controls, decoration, logos | V C |
| 1.4.4 (AA) Resize text | Text enlarges to 200% with nothing lost or cut off | C |
| 1.4.5 (AA) Images of text | Real text is used instead of pictures of text | V C |
| 1.4.10 (AA) Reflow | No sideways scrolling at 320 CSS px wide, except maps, data tables and similar | C |
| 1.4.11 (AA) Non-text contrast | Whatever is needed to identify a control, its state or an icon's meaning is at least 3:1 against what is next to it. A faint border only fails if the control can't be identified without it | V C |
| 1.4.12 (AA) Text spacing | Nothing breaks with more line, paragraph, letter and word spacing | C |
| 1.4.13 (AA) Content on hover or focus | Tooltips and popovers can be dismissed, hovered over, and stay until dismissed | C |

## Operable

| Criterion | Check | Seen in |
|---|---|---|
| 2.1.1 (A) Keyboard | Everything works by keyboard, including custom controls and hover-only actions | C |
| 2.1.2 (A) No keyboard trap | Focus can always leave a component | C |
| 2.1.4 (A) Character key shortcuts | Single-letter shortcuts can be turned off or changed | C |
| 2.2.1 (A) Timing adjustable | Time limits can be turned off, adjusted or extended | C F |
| 2.2.2 (A) Pause, stop, hide | Movement that starts by itself, lasts over 5 seconds and sits beside other content can be paused, stopped or hidden; so can auto-updating content | C F |
| 2.3.1 (A) Three flashes | Nothing flashes more than 3 times in a second | C |
| 2.4.1 (A) Bypass blocks | Repeated content can be skipped | C |
| 2.4.2 (A) Page titled | Each page has a title describing its topic or purpose | C |
| 2.4.3 (A) Focus order | Focus moves in an order that keeps meaning | C |
| 2.4.4 (A) Link purpose | Links make sense from their text or immediate context | V C |
| 2.4.5 (AA) Multiple ways | More than one way to find a page, except steps in a process | V F |
| 2.4.6 (AA) Headings and labels | Headings and labels that exist describe their topic or purpose | V C |
| 2.4.7 (AA) Focus visible | Keyboard focus can be seen. In a text field, the typing cursor counts, so a removed outline there is best practice; on buttons and links with no other cue it is a failure | C |
| 2.4.11 (AA) Focus not obscured | Sticky headers, footers and sheets don't entirely hide the focused item | C |
| 2.5.1 (A) Pointer gestures | Swipes, pinches and other path or multi-finger gestures have a simple tap alternative | C F |
| 2.5.2 (A) Pointer cancellation | Actions fire on release, or can be aborted or undone | C |
| 2.5.3 (A) Label in name | The accessible name contains the visible label, so voice users can say what they see | C |
| 2.5.4 (A) Motion actuation | Shaking or tilting has an on-screen alternative and can be turned off | C F |
| 2.5.7 (AA) Dragging movements | Anything dragged can also be done with taps | C F |
| 2.5.8 (AA) Target size (minimum) | Targets are at least 24×24 CSS px, or spaced far enough apart; links within a sentence are exempt | V C |

## Understandable

| Criterion | Check | Seen in |
|---|---|---|
| 3.1.1 (A) Language of page | The page language is set, and correct | C |
| 3.1.2 (AA) Language of parts | Passages in another language are marked | C |
| 3.2.1 (A), 3.2.2 (A) On focus, on input | Focusing or changing a field doesn't unexpectedly change the page or submit | C F |
| 3.2.3 (AA), 3.2.4 (AA) Consistency | Repeated navigation keeps its order; the same function keeps the same name and icon | V |
| 3.2.6 (A) Consistent help | If help is offered on several pages, it is in the same relative place | V |
| 3.3.1 (A) Error identification | The field in error is identified and the error is described in text | V C |
| 3.3.2 (A) Labels or instructions | Fields have visible labels or instructions, including required fields and formats | V |
| 3.3.3 (AA) Error suggestion | Errors say how to fix them when that is known | V C |
| 3.3.4 (AA) Error prevention | Submissions with legal or financial consequences, or that change or delete stored user data, can be reversed, checked or confirmed | V F |
| 3.3.7 (A) Redundant entry | Nobody has to re-enter the same information in one process | F |
| 3.3.8 (AA) Accessible authentication | Login doesn't depend on memory or puzzles without an alternative or help; allow paste and password managers | C F |

## Robust

| Criterion | Check | Seen in |
|---|---|---|
| 4.1.2 (A) Name, role, value | Every control, especially a custom one, exposes its name, role and state | C |
| 4.1.3 (AA) Status messages | "Saved", error counts and similar updates are announced without moving focus | C |

4.1.1 Parsing was removed in WCAG 2.2. Don't cite it.

## Best practice

Report these as *best practice*, not as WCAG A/AA failures:
- **Touch targets around 44×44 px** for main actions. AA only requires 24×24; 44×44 is AAA (2.5.5).
- **Placeholder as the only label:** a placeholder disappears on typing, which strains memory. Whether it also fails 3.3.2 is debated, so mark confidence medium. Check separately whether the code gives the field a name (1.3.1, 4.1.2).
- **A clear focus outline on text fields too**, since a thin typing cursor is easy to miss.
- **Labels close to their field**, above or to the left for text boxes and to the right for checkboxes and radio buttons.
- **Heading levels that start at h1 and don't skip.**
- **Icons paired with visible text**, rather than icons alone.
- **Plain, short wording** for the audience. WCAG's reading level criterion is AAA (3.1.5).
- **Whitespace and headings that group related content.**
- **Important feedback shown prominently** and near where the user is looking.

## Sources

- Why and who: https://www.w3.org/WAI/fundamentals/accessibility-intro/
- Four principles: https://www.w3.org/WAI/fundamentals/accessibility-principles/
- Design tips: https://www.w3.org/WAI/tips/designing/
- Easy checks: https://www.w3.org/WAI/test-evaluate/preliminary/
- Criteria, levels and exceptions: https://www.w3.org/TR/WCAG22/
- What each criterion means, with examples: https://www.w3.org/WAI/WCAG22/Understanding/
- Techniques for each criterion: https://www.w3.org/WAI/WCAG22/quickref/

Levels and thresholds checked against WCAG 2.2 on 2026-12-15.
