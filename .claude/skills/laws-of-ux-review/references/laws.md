# The 30 Laws of UX

Based on the list at https://lawsofux.com/ by Jon Yablonski, read 2026-12-15. Explanations, checks and cautions here are original wording for design reviews. Follow each link for the source, examples and research.

**Contents:** [Choice and simplicity](#choice-and-simplicity) · [Memory and load](#memory-and-load) · [Visual grouping](#visual-grouping) · [Attention and appearance](#attention-and-appearance) · [Expectations and learning](#expectations-and-learning) · [Action and speed](#action-and-speed) · [Motivation and lasting impression](#motivation-and-lasting-impression) · [Reviewer's own thinking](#reviewers-own-thinking)

## Choice and simplicity

### [Hick's Law](https://lawsofux.com/hicks-law/)
- **Means:** More options, or more complex ones, make a decision slower.
- **Check:** How many choices compete at each step? Is there a sensible default or recommendation? Could rare options wait until later?
- **Watch out:** It concerns decisions, not finding a known item in an ordered list. Splitting one easy screen into many steps can be slower overall.

### [Choice Overload](https://lawsofux.com/choice-overload/)
- **Means:** Too many options can leave people overwhelmed, stuck or less happy with what they chose.
- **Check:** Can people filter, search or compare? Are options different enough to tell apart?
- **Watch out:** The effect varies with context. A large set is fine when people know what they want. Use Hick's for slow choices, and this for stressful or abandoned ones.

### [Occam's Razor](https://lawsofux.com/occams-razor/)
- **Means:** Prefer the simplest option that does the job equally well.
- **Check:** Can any element, field or step be removed without hurting the task?
- **Watch out:** Simplest for the user, not merely emptiest. Removing needed information isn't simplification.

### [Tesler's Law](https://lawsofux.com/teslers-law/)
- **Means:** Some complexity can't be removed. Either the system or the user has to handle it.
- **Check:** Is the user calculating, converting or re-entering something the system could do?
- **Watch out:** When the system takes over, people still need to see and correct the result, above all with money.

### [Pareto Principle](https://lawsofux.com/pareto-principle/)
- **Means:** A small share of causes often produces most of the effect.
- **Check:** Do the most frequent tasks get the most prominent space and the least effort?
- **Watch out:** 80/20 is a rough pattern. Don't claim a feature is in the "20%" without usage data, and don't dismiss rare but critical needs such as accessibility.

## Memory and load

### [Cognitive Load](https://lawsofux.com/cognitive-load/)
- **Means:** Understanding and using an interface takes mental effort, which is limited.
- **Check:** What takes effort without helping the task: decoration, jargon, duplicate information, unclear labels?
- **Watch out:** Too broad on its own. Name the specific source of the load, and prefer a more specific law if one fits.

### [Working Memory](https://lawsofux.com/working-memory/)
- **Means:** People can hold only a little information for a short time.
- **Check:** Must anyone remember an amount, name or choice from one screen to the next? Is it carried over for them?
- **Watch out:** Applies to holding information mid-task, not to long-term learning.

### [Miller's Law](https://lawsofux.com/millers-law/)
- **Means:** Short-term memory has a small capacity, so grouped content is easier to handle.
- **Check:** Are long numbers, codes or lists that must be remembered broken into groups?
- **Watch out:** Not a rule that menus may have at most seven items. Visible options don't need to be memorised.

### [Chunking](https://lawsofux.com/chunking/)
- **Means:** Breaking information into meaningful groups makes it easier to scan and understand.
- **Check:** Are long forms, lists and amounts divided into labelled, logical sections?
- **Watch out:** Groups must match how users think about the task, not the database or team structure.

### [Serial Position Effect](https://lawsofux.com/serial-position-effect/)
- **Means:** The first and last items in a series are remembered best.
- **Check:** Are the key items in a list or navigation bar at the ends, not buried in the middle?
- **Watch out:** About recall. Don't break an expected order, such as by date, to exploit it.

## Visual grouping

Cite the one law that best explains the grouping problem, not all five.

### [Law of Proximity](https://lawsofux.com/law-of-proximity/)
- **Means:** Things placed close together look related.
- **Check:** Is each label nearer to its own field than to the next? Are related items closer than unrelated ones?
- **Watch out:** Equal spacing everywhere gives no grouping signal at all.

### [Law of Similarity](https://lawsofux.com/law-of-similarity/)
- **Means:** Things that look alike seem to belong together or work the same way.
- **Check:** Do all tappable items look tappable? Does anything look like a control but isn't one?
- **Watch out:** Similarity by colour alone fails some users.

### [Law of Common Region](https://lawsofux.com/law-of-common-region/)
- **Means:** Items inside a shared boundary or background look like a group.
- **Check:** Do cards and panels contain what belongs together, and only that?
- **Watch out:** Boxes inside boxes add clutter. Spacing is often enough.

### [Law of Uniform Connectedness](https://lawsofux.com/law-of-uniform-connectedness/)
- **Means:** Items joined by a line, shape or colour look more related than unjoined ones.
- **Check:** Are sequences, parent–child items or who-pays-whom links shown as connected?
- **Watch out:** Accidental connections, such as a shared colour, suggest links that don't exist.

### [Law of Prägnanz](https://lawsofux.com/law-of-pr%C3%A4gnanz/)
- **Means:** People read complex or ambiguous visuals in the simplest way they can.
- **Check:** Could an icon, chart or layout be read two ways? Is the simplest reading the right one?
- **Watch out:** About perceiving shapes and structure, not a general argument for minimalism.

## Attention and appearance

### [Selective Attention](https://lawsofux.com/selective-attention/)
- **Means:** People notice what seems relevant to their goal and miss the rest.
- **Check:** Would someone focused on the task notice key messages and changes? Does anything important look like an advert?
- **Watch out:** A still image can't show whether people notice a change. Mark that as needing a test.

### [Von Restorff Effect](https://lawsofux.com/von-restorff-effect/)
- **Means:** The item that differs from its neighbours stands out and is remembered.
- **Check:** Is the main action or key number visually distinct? Are too many things emphasised at once?
- **Watch out:** Don't rely on colour alone, and take care with motion.

### [Aesthetic-Usability Effect](https://lawsofux.com/aesthetic-usability-effect/)
- **Means:** Attractive designs seem easier to use, and people forgive their small flaws.
- **Check:** Does the visual quality support trust? Could polish be hiding a real problem?
- **Watch out:** It affects reviewers and test participants too. Judge completed tasks, not compliments. Never use it to justify a matter of taste.

## Expectations and learning

### [Jakob's Law](https://lawsofux.com/jakobs-law/)
- **Means:** People expect your product to work like others they already use.
- **Check:** Do common patterns behave as expected? Does any unusual pattern earn its learning cost?
- **Watch out:** Name the products these users know. "Users expect this" without a source is an assumption.

### [Mental Model](https://lawsofux.com/mental-model/)
- **Means:** People act on their own idea of how a system works.
- **Check:** Do terms and structure match how users describe the task? Where might their idea differ from how it really works?
- **Watch out:** Mental models come from research. Without interviews, mark the claim `[to confirm]`.

### [Paradox of the Active User](https://lawsofux.com/paradox-of-the-active-user/)
- **Means:** People start using a product straight away instead of reading instructions.
- **Check:** Can a new user succeed without a tutorial? Does help appear at the moment it's needed?
- **Watch out:** The answer is in-context guidance, not a longer introduction.

### [Postel's Law](https://lawsofux.com/postels-law/)
- **Means:** Accept varied input, and give back clear, consistent output.
- **Check:** Are reasonable formats accepted, such as `150000`, `150.000` or `150k`? Is the result shown consistently?
- **Watch out:** If input is ambiguous, confirm how it was understood. Don't guess silently with money.

## Action and speed

### [Fitts's Law](https://lawsofux.com/fittss-law/)
- **Means:** Targets that are small or far away take longer to hit.
- **Check:** Are frequent targets large, well spaced and easy to reach? Are destructive actions kept apart from common ones?
- **Watch out:** Measure before claiming a size problem. WCAG 2.2 sets 24×24 CSS px as its AA minimum, with exceptions; platform guidance suggests about 44–48.

### [Doherty Threshold](https://lawsofux.com/doherty-threshold/)
- **Means:** People stay engaged when the system responds quickly, within about 400 ms.
- **Check:** Does every action get quick visible feedback? Do longer waits show progress?
- **Watch out:** Can't be judged from an image. Prototype speed doesn't predict product speed. Don't recommend artificial delays that mislead people.

### [Flow](https://lawsofux.com/flow/)
- **Means:** People become absorbed when challenge matches skill and feedback is clear.
- **Check:** Do interruptions, needless confirmations or dead ends break concentration?
- **Watch out:** Suits longer, absorbing activities. Rarely relevant to quick utility tasks, where the goal is to finish.

### [Parkinson's Law](https://lawsofux.com/parkinsons-law/)
- **Means:** Tasks grow to fill the time available.
- **Check:** Do defaults, autofill and tight scope keep the task as short as users expect?
- **Watch out:** Not a reason for countdowns or time pressure.

## Motivation and lasting impression

### [Goal-Gradient Effect](https://lawsofux.com/goal-gradient-effect/)
- **Means:** People push harder as they get closer to finishing.
- **Check:** In multi-step tasks, is honest progress visible? Is it clear what's left?
- **Watch out:** Unnecessary for a one-step task. Don't recommend invented progress; it costs trust.

### [Zeigarnik Effect](https://lawsofux.com/zeigarnik-effect/)
- **Means:** Unfinished tasks tend to stay on people's minds.
- **Check:** Can people see and resume what they left unfinished, such as a draft or an unsettled debt?
- **Watch out:** Easily turned into nagging. Reminders should serve the user, and not shame them in front of others.

### [Peak-End Rule](https://lawsofux.com/peak-end-rule/)
- **Means:** People judge an experience mostly by its most intense moment and its ending.
- **Check:** Does the task end with clear, reassuring confirmation? What is the worst moment, and is it eased?
- **Watch out:** Fix the painful moment before adding delight. A quick frequent task needs a short ending, not a celebration.

## Reviewer's own thinking

### [Cognitive Bias](https://lawsofux.com/cognitive-bias/)
- **Means:** Mental shortcuts distort judgement without our noticing.
- **Check:** Have you looked for evidence against your own findings? Does the design steer users through a bias, such as a loaded default?
- **Watch out:** Mainly a check on the review itself. For a user-facing problem, name the specific bias.
