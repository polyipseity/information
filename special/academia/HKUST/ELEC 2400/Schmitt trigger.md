---
aliases:
  - ELEC 2400 Schmitt trigger
  - ELEC2400 Schmitt trigger
  - HKUST ELEC 2400 Schmitt trigger
  - HKUST ELEC2400 Schmitt trigger
  - Schmitt trigger
tags:
  - flashcard/active/special/academia/HKUST/ELEC_2400/Schmitt_trigger
  - language/in/English
---

# Schmitt trigger

A Schmitt trigger is a comparator with hysteresis. Wire the output back to the non-inverting input and the circuit gains a second threshold, so a noisy input crosses the reference once instead of chattering across it. Driving an RC circuit from that feedback makes a square waveform generator.

---

Flashcards for this section are as follows:

- what gives a Schmitt trigger two thresholds instead of one? ::@:: Positive feedback from the output back to the non-inverting input.

## comparator chatter and the circuit

### comparator chatter

An operational amplifier in open loop is a comparator: it compares $V_{in}$ with a reference, here $V_{ref} = 0\text{ V}$. Noise riding on $V_{in}$ drags the input back and forth across that level, and a fast comparator answers each crossing at once, so $V_o$ makes multiple crossings before it settles at the required value.

---

Flashcards for this section are as follows:

- a comparator built from an operational amplifier in open loop compares $V_{in}$ with a reference $V_{ref} = 0\text{ V}$ while noise rides on $V_{in}$; what does a fast comparator do at each crossing? ::@:: It flips at once on the noise, so $V_o$ makes multiple crossings before settling at the required value.

### circuit

A bistable circuit has two stable states, and positive feedback around an operational amplifier produces one. Take the [non-inverting amplifier](non-inverting%20amplifier.md) and swap its $V_+$ and $V_-$ connections: the feedback turns positive, and the divider now sits on the non-inverting terminal, $R_1$ to ground and $R_2$ to the output. No input can then hold the output in between, so it saturates at the positive power rail $V_{dd}$ or the negative power rail $-V_{ss}$.

The rails are the stable solutions positive feedback admits: the amplifier's own characteristic is flat at $V_{dd}$ and at $-V_{ss}$. The divider returns $V_+ = \frac{R_1}{R_1+R_2}V_o$ while $V_{in}$ holds $V_-$, so the feedback line runs with slope $\frac{R_1}{R_1+R_2}$ and cuts the characteristic three times. Two crossings sit on the flat rails, and those are the two states. The middle one satisfies the loop too, but nothing rests there: any deviation, however small, grows instead of dying away.

![Schmitt trigger circuit: an operational amplifier with V in arriving at its inverting input, and a rail above the triangle carrying the R 1 R 2 divider from ground into the non-inverting input, R 2 returning down to the output node beside V o](attachments/schmitt_trigger.svg)

---

Flashcards for this section are as follows:

- where does the output $V_o$ of a bistable circuit sit, when positive feedback around an operational amplifier is set up by swapping the $V_+$ and $V_-$ connections of a non-inverting amplifier? ::@:: At the positive power rail $V_{dd}$ or the negative power rail $-V_{ss}$, the two states that positive feedback admits.
- a bistable circuit built from an operational amplifier has its two stable states at $V_o = V_{dd}$ and $V_o = -V_{ss}$, and its loop admits a third solution on the steep middle of the characteristic; why can the output never rest there? ::@:: Any deviation from it grows instead of dying away, so the smallest disturbance sends $V_o$ to one of the two flat rails.
- a comparator has $V_{in}$ at its inverting input and its output at $V_o$; where do the divider resistors $R_1$ and $R_2$ of a non-inverting amplifier go to turn that comparator into a Schmitt trigger? ::@:: $R_1$ from the non-inverting input to ground and $R_2$ from $V_o$ to that same input: the divider sits on the non-inverting terminal instead of the inverting one, so the feedback turns positive.
- which terminal of the operational amplifier in a Schmitt trigger takes the input $V_{in}$, and which takes the tap of the divider $R_1$, $R_2$? <p> ![Schmitt trigger circuit: an operational amplifier with V in arriving at its inverting input, and a rail above the triangle carrying the R 1 R 2 divider from ground into the non-inverting input, R 2 returning down to the output node beside V o](attachments/schmitt_trigger.svg) ::@:: $V_{in}$ reaches the inverting input, and the tap of $R_1$ and $R_2$ sits on the non-inverting input, with $R_1$ to ground and $R_2$ back to the output node $V_o$.
- draw a Schmitt trigger around an operational amplifier: where do $R_1$, $R_2$, $V_{in}$ and $V_o$ go? ::@:: $V_{in}$ into the inverting input, $R_1$ from the non-inverting input to ground, $R_2$ from the output to that same input, and $V_o$ at the output node. <p> ![Schmitt trigger circuit: an operational amplifier with V in arriving at its inverting input, and a rail above the triangle carrying the R 1 R 2 divider from ground into the non-inverting input, R 2 returning down to the output node beside V o](attachments/schmitt_trigger.svg)

## thresholds, hysteresis and the square wave

### thresholds

The tap sits at $V_+$, and $V_{in}$ stays outside the loop, so the output alone decides what the tap sees. Set $V_{ss} = V_{dd}$ and start from $V_o = V_{dd}$: the divider puts the tap at $V_H = \frac{R_1}{R_1+R_2}V_{dd}$, the high threshold, and the output stays there as long as $V_{in} < V_H$.

Raise $V_{in}$ past $V_H$ and the output trips to $-V_{dd}$. The divider drags the tap down to $V_L = -\frac{R_1}{R_1+R_2}V_{dd}$, and the output holds $-V_{dd}$ as long as $V_{in} > V_L$, the low threshold.

The sense is inverted because $V_{in}$ works on the inverting terminal: a high input drives the output low, a low input drives it high.

Each threshold is where one of those stable crossings disappears. Above $V_H$ the crossing at $+V_{dd}$ no longer exists and the low rail is the only solution left; below $V_L$ the crossing at $-V_{dd}$ is gone instead. Between them both crossings exist, so the output holds whichever state it is in.

---

Flashcards for this section are as follows:

- a Schmitt trigger built from an operational amplifier holds $R_1$ from the non-inverting terminal to ground, $R_2$ from the output to that terminal, and $V_{in}$ at the inverting terminal, with $V_{ss} = V_{dd}$; what are its thresholds $V_H$ and $V_L$? ::@:: $V_H = \frac{R_1}{R_1+R_2}V_{dd}$ while $V_o = +V_{dd}$, and $V_L = -\frac{R_1}{R_1+R_2}V_{dd}$ while $V_o = -V_{dd}$.
- a Schmitt trigger with $R_1$ from its non-inverting terminal to ground, $R_2$ from its output $V_o$ to that terminal, $V_{in}$ at its inverting terminal and $V_{ss} = V_{dd}$ sits at $V_o = +V_{dd}$; what happens as $V_{in}$ rises past the high threshold $V_H$? ::@:: The output trips to $-V_{dd}$, the divider drags the tap to $V_L$, and $V_o$ holds there as long as $V_{in} > V_L$.
- in a Schmitt trigger whose non-inverting tap sits at $V_H = \frac{R_1}{R_1+R_2}V_{dd}$ while $V_o = +V_{dd}$, why does the output switch at $V_H$ and $V_L$ rather than anywhere between them? ::@:: Past $V_H$ the crossing at $+V_{dd}$ no longer exists and the low rail is the only solution left, while below $V_L$ the crossing at $-V_{dd}$ is gone instead; between the two both crossings exist.
- in a Schmitt trigger built from an operational amplifier, with $V_{in}$ at the inverting terminal, what does a high $V_{in}$ do to the output $V_o$, and what does a low $V_{in}$ do? ::@:: A high $V_{in}$ drives $V_o$ low and a low $V_{in}$ drives it high: the output moves opposite to the input.

### hysteresis

A circuit with hysteresis answers to more than the input at its terminals: the output depends on which threshold the input crossed last. A Schmitt trigger switches when the input is pushed past a threshold and holds the other state; a push back past the second threshold returns it.

Plotting $V_o$ against $V_{in}$ gives the direct-current (DC) transfer characteristic of the Schmitt trigger. The output holds $+V_{dd}$ until $V_{in}$ climbs to $V_H$, drops there to $-V_{dd}$, holds low until $V_{in}$ falls back to $V_L$, and rises there again. The curve never retraces itself.

$\Delta V_{hys} = V_H - V_L$ is the hysteresis window, and $R_1$ and $R_2$ adjust it. With $V_{ref} = 0$, a suitably sized window keeps out the multiple crossings a noisy input brings to a plain comparator, at the cost of a shifted output waveform, since $V_H \neq V_L \neq 0$.

![Schmitt trigger transfer characteristic: the output sits at V dd until the input rises to the high threshold V H, drops to minus V dd there, stays low until the input falls to the low threshold V L, and returns to V dd there, the two thresholds spanning the hysteresis window](attachments/schmitt_hysteresis.svg)

---

Flashcards for this section are as follows:

- what quantity measures the hysteresis of a Schmitt trigger with thresholds $V_H$ and $V_L$, and what adjusts it? ::@:: $\Delta V_{hys} = V_H - V_L$ is the hysteresis window, and $R_1$ and $R_2$ adjust it.
- a Schmitt trigger has $V_{ss} = V_{dd}$ and thresholds $V_H = \frac{R_1}{R_1+R_2}V_{dd}$, $V_L = -\frac{R_1}{R_1+R_2}V_{dd}$; at which values of $V_{in}$ does the direct-current (DC) transfer characteristic jump between $+V_{dd}$ and $-V_{dd}$? ::@:: $V_o$ drops to $-V_{dd}$ at $V_{in} = V_H$ and returns to $+V_{dd}$ at $V_{in} = V_L$, so the curve never retraces itself. <p> ![Schmitt trigger transfer characteristic: the output sits at V dd until the input rises to the high threshold V H, drops to minus V dd there, stays low until the input falls to the low threshold V L, and returns to V dd there, the two thresholds spanning the hysteresis window](attachments/schmitt_hysteresis.svg)
- draw the transfer characteristic of a Schmitt trigger with thresholds $V_H$ and $V_L$ on $V_o$-against-$V_{in}$ axes: which way does the trace run, and what do the two vertical segments mark? ::@:: The trace runs right along $+V_{dd}$ to $V_H$, drops to $-V_{dd}$, carries on right, then comes back along $-V_{dd}$ to $V_L$ and jumps up. Those two vertical segments are the jumps, and $\Delta V_{hys}$ is the gap between them. <p> ![Schmitt trigger transfer characteristic: the output sits at V dd until the input rises to the high threshold V H, drops to minus V dd there, stays low until the input falls to the low threshold V L, and returns to V dd there, the two thresholds spanning the hysteresis window](attachments/schmitt_hysteresis.svg)
- a Schmitt trigger has thresholds $V_H$ and $V_L$ and compares $V_{in}$ against $V_{ref} = 0$; what does sizing its hysteresis window do against a noisy input, and what does it cost? ::@:: It keeps out the multiple crossings that a noisy input brings, but the output waveform shifts since $V_H \neq V_L \neq 0$.
- what holds a Schmitt trigger in the state it is in, and what makes it change? ::@:: It holds that state until the input is pushed past a threshold, then switches to the other; a push past the second threshold sends it back.
- why can the input of a Schmitt trigger with thresholds $V_H$ and $V_L$ wander between them without moving the output $V_o$? ::@:: Both crossings exist between the thresholds, so neither state is in danger and $V_o$ stays put.

### square waveform generator

Two changes turn a Schmitt trigger into a square waveform generator: make the hysteresis window $\Delta V_{hys}$ large, and drive an RC circuit from the comparator output. The output then swings square between $V_{dd}$ and $-V_{dd}$, while the RC voltage charges and discharges between $V_H$ and $V_L$. That rectangle is the ideal; a real comparator spends a finite time changing its output, so each vertical jump is a short transition rather than a step. Once the RC time constant is much larger than the period, the capacitor cannot follow the edge and keeps charging at its own slow rate while the output moves, stretching each corner into a visible ramp. When those ramps fill the cycle, the same circuit puts out a triangle.

---

Flashcards for this section are as follows:

- a Schmitt trigger has thresholds $V_H$ and $V_L$ and an output that sits at $V_{dd}$ or $-V_{dd}$; how is it turned into a square waveform generator, and what does the output then swing between? ::@:: Make the hysteresis window $\Delta V_{hys}$ large and drive an RC circuit from the comparator output. The output then swings square between $V_{dd}$ and $-V_{dd}$, while the RC voltage moves between $V_H$ and $V_L$.
- under what condition on the RC circuit driven by a square waveform generator's output does a triangular waveform come out instead of a square? ::@:: When the RC time constant is much larger than the period.
- an ideal square waveform generator jumps at once from $V_{dd}$ to $-V_{dd}$; what does a comparator made from an operational amplifier do at each jump? ::@:: It spends a finite time changing its output, so each jump is a short transition rather than a step.
- in a square waveform generator whose RC time constant is much larger than the period, what happens to each corner of the square output? ::@:: The capacitor cannot follow the edge, so it keeps charging at its own slow rate while the output moves, stretching each corner into a visible ramp.
