---
aliases:
  - ELEC 2400 instrumentation amplifier
  - ELEC2400 instrumentation amplifier
  - HKUST ELEC 2400 instrumentation amplifier
  - HKUST ELEC2400 instrumentation amplifier
  - in-amp
  - instrumentation amplifier
tags:
  - flashcard/active/special/academia/HKUST/ELEC_2400/instrumentation_amplifier
  - language/in/English
---

# instrumentation amplifier

An instrumentation amplifier is a difference amplifier whose two inputs are buffered, so it amplifies $V_2 - V_1$ without drawing current from either source and without matched source resistances. Two [operational amplifiers](operational%20amplifier.md) take $V_1$ and $V_2$ directly at their non-inverting terminals, and one $R_1$ returns each output to its own inverting terminal. The two inverting terminals join through $R$, the gain resistor.

---

Flashcards for this section are as follows:

- why does an instrumentation amplifier amplify $V_2-V_1$ without loading either source? ::@:: Both inputs go to non-inverting terminals of separate operational amplifiers, so each source faces an open circuit, and one $R_1$ returns that amplifier's output to its own inverting terminal.
- an instrumentation amplifier joins its two inverting terminals through a gain resistor $R$; what current does $R$ carry, and why? ::@:: $\frac{V_2-V_1}{R}$, because feedback holds each inverting terminal at its amplifier's input voltage, so the whole difference sits across $R$.

## built from two non-inverting amplifiers

Each input gets its own [non-inverting amplifier](non-inverting%20amplifier.md). Each output returns $R_1$ to its own tap, and the two taps share the gain resistor $R$.

The virtual short holds the gain resistor's ends at $V_2$ and $V_1$, so it carries $\frac{V_2-V_1}{R}$. Nothing enters the operational amplifier inputs, so both $R_1$ resistors carry that same current, and each output sits one $R_1$ drop beyond its own tap. The drops over $R$ and both $R_1$ resistors give $V_o = I(R + 2R_1) = \left(1+\frac{2R_1}{R}\right)(V_2-V_1)$.

The input resistance is high, so no current is drawn from the sources, unlike the plain [difference amplifier](differential%20amplifier.md#difference%20amplifier), which loads them with its own matched input resistors. Gain follows $R$ alone, where the four-resistor version needs a matched pair changed.

The cost is a differential output, which exists only between the two operational amplifier outputs. Each output carries the common-mode level plus half the amplified difference.

![instrumentation amplifier: two operational amplifiers whose non-inverting inputs carry V 2 and V 1, a string of R 1, R, and R 1 between the two outputs with each inverting input tapping the string, and the output read between the two op-amp outputs](attachments/instrumentation_amplifier.svg)

---

Flashcards for this section are in the following format:

- two non-inverting amplifiers, one per input, return $R_1$ from each output to its own tap and share a gain resistor $R$ between the two taps; what is the differential output? ::@:: $V_o = \left(1+\frac{2R_1}{R}\right)(V_2-V_1)$: the current $\frac{V_2-V_1}{R}$ crosses $R$ and then both $R_1$ resistors on its way out.
- a two-amplifier instrumentation amplifier takes $V_o$ between its two operational amplifier outputs; what sits between those outputs, and where does each inverting terminal tap? ::@:: $R_1$, then $R$, then another $R_1$, with each inverting terminal tapped between its own output's $R_1$ and $R$. <p> ![instrumentation amplifier: two operational amplifiers whose non-inverting inputs carry V 2 and V 1, a string of R 1, R, and R 1 between the two outputs with each inverting input tapping the string, and the output read between the two op-amp outputs](attachments/instrumentation_amplifier.svg)
- a two-amplifier instrumentation amplifier returns $R_1$ from each output to its own tap and shares $R$ between the taps; which resistor sets its gain, and what does that save over the four-resistor difference amplifier? ::@:: $R$ sets the gain, where the four-resistor version needs a matched pair changed together, and the input resistance stays high; the cost is a differential output.
- a two-amplifier instrumentation amplifier returns $R_1$ from each output to its own tap; why does each output sit one $R_1$ drop beyond its own tap? ::@:: Both $R_1$ carry the same current $\frac{V_2-V_1}{R}$ outward, so each drops the same voltage, and the output stands that much further from its tap.

## single-ended output

A following filter or analog-to-digital converter reads against ground, so one output used on its own would carry the common-mode level into it. The usual cure adds a third operational amplifier as a difference amplifier; this circuit grounds the far end of the resistor string instead.

The differential-output and single-ended circuits rest on the same skeleton. Each amplifier takes its signal at the non-inverting terminal, and negative feedback holds that amplifier's inverting terminal at the same potential. One resistor joining the two inverting terminals then carries the input difference as a current.

The single-ended version keeps the two non-inverting inputs at $V_2$ and $V_1$ and keeps the joining resistor, renamed $R_G$. The top amplifier feeds back through $R_2$ rather than $R_1$. The two $R_1$ resistors stop returning each output to its own tap: they sit in series between the top tap and the bottom node, and the bottom amplifier's output drives their midpoint. The bottom node, no longer an output, goes to ground through a second $R_2$.

The virtual short pins the top tap at $V_2$ and the bottom node at $V_1$, so $R_G$ carries $\frac{V_2-V_1}{R_G}$ from one to the other.

Two junctions supply that current. At the top tap the top $R_2$ feeds the $R_G$ current and whatever the upper $R_1$ carries. At the bottom node the lower $R_1$'s current and the $R_G$ current both leave through the bottom $R_2$. With $V_B$ the midpoint where the bottom amplifier's output sits, the two balances read $\frac{V_o-V_2}{R_2} = \frac{V_2-V_B}{R_1} + \frac{V_2-V_1}{R_G}$ and $\frac{V_B-V_1}{R_1} + \frac{V_2-V_1}{R_G} = \frac{V_1}{R_2}$.

Substituting the second into the first gives $V_o = \left(1+\frac{R_2}{R_1}+\frac{2R_2}{R_G}\right)(V_2-V_1)$.

The three terms divide the work. The $1$ is the difference arriving whole, because the bottom node's $R_2$ cancels the level the top tap carries. $\frac{R_2}{R_1}$ is the top $R_2$ scaled by the current the $R_1$ pair carries, $\frac{V_2-V_1}{R_1}$. $\frac{2R_2}{R_G}$ is $R_G$'s current counted twice: it leaves the top tap, so $V_o$ must supply it, and it arrives at the bottom node, so the bottom $R_2$ must sink it.

The bottom node's ground subtracts the common-mode level. Drop it and the circuit stops reporting a difference: $V_2$ rides through into the output and $V_o = V_2 + (V_2-V_1)\left(\frac{R_2}{R_1}+\frac{2R_2}{R_G}\right)$.

Gain depends on two ratios, $\frac{R_2}{R_1}$ and $\frac{R_2}{R_G}$, so the absolute resistances do not set it and $R_G$ alone trims the gain. The input resistance stays high, since both signals enter non-inverting terminals.

![instrumentation amplifier with a single-ended output: the top amplifier feeds back through R 2 to the top tap, a string of R 2, R 1, R 1 and R 2 runs from V o down to ground, R G joins the top tap to the bottom node, and the bottom amplifier drives the midpoint of the two R 1 while its inverting terminal sits on the bottom node](attachments/instrumentation_amplifier_single_ended.svg)

---

Flashcards for this section are in the following format:

- a following stage reads its input against ground, so a differential output such as $V_o$ would need a third operational amplifier to subtract the common-mode level; how does a single-ended instrumentation amplifier avoid it? ::@:: It grounds the far end of the string: a second $R_2$ takes the bottom node to ground, the bottom amplifier drives the midpoint of the two $R_1$, and $V_o$ comes from the top amplifier alone.
- in a single-ended instrumentation amplifier, which of $R_2$ and $R_1$ returns each operational amplifier's output to its own inverting terminal? ::@:: The top amplifier returns $R_2$, from $V_o$ to the top tap; the bottom amplifier returns the lower $R_1$, from its own output at the midpoint to the bottom node.
- a single-ended instrumentation amplifier has its top tap at $V_2$ and its bottom node at $V_1$; what does the string look like, and where does $R_G$ sit? ::@:: Reading down from $V_o$: $R_2$, the top tap, $R_1$, the midpoint, $R_1$, the bottom node, $R_2$, ground, with $R_G$ bridging the two taps. <p> ![instrumentation amplifier with a single-ended output: the top amplifier feeds back through R 2 to the top tap, a string of R 2, R 1, R 1 and R 2 runs from V o down to ground, R G joins the top tap to the bottom node, and the bottom amplifier drives the midpoint of the two R 1 while its inverting terminal sits on the bottom node](attachments/instrumentation_amplifier_single_ended.svg)
- in a single-ended instrumentation amplifier $R_G$ carries $\frac{V_2-V_1}{R_G}$; why does that current enter the gain twice? ::@:: It leaves at the top tap, so the top $R_2$ must supply it on the way to $V_o$, and it arrives at the bottom node, so the bottom $R_2$ must sink it on the way to ground.
- the gain of a single-ended instrumentation amplifier is $V_o = \left(1+\frac{R_2}{R_1}+\frac{2R_2}{R_G}\right)(V_2-V_1)$; what does each of the three terms contribute? ::@:: The $1$ is the difference arriving whole, $\frac{R_2}{R_1}$ is the top $R_2$ scaled by the $R_1$ pair's current, and $\frac{2R_2}{R_G}$ is $R_G$'s current counted at both ends.
- a single-ended instrumentation amplifier loses its bottom $R_2$; what does $V_o$ become, and why? ::@:: $V_o = V_2 + (V_2-V_1)\left(\frac{R_2}{R_1}+\frac{2R_2}{R_G}\right)$, because the bottom node then keeps no ground reference, so $V_2$ rides through into the output.
- a single-ended instrumentation amplifier's gain $\left(1+\frac{R_2}{R_1}+\frac{2R_2}{R_G}\right)$ depends on two ratios; which resistor trims the gain without touching another? ::@:: $R_G$, because $\frac{R_2}{R_1}$ and $\frac{R_2}{R_G}$ set the gain, so the absolute resistances are free.
- a differential-output instrumentation amplifier puts $R$ between its two inverting nodes and a single-ended one puts $R_G$ there; how does the rest of the two circuits differ? ::@:: Both take $V_2$ and $V_1$ at non-inverting terminals and hold their inverting terminals there by feedback; the differential version returns each output through $R_1$ to its own tap, while the single-ended version returns the top output through $R_2$ and drives the midpoint with the bottom amplifier.
