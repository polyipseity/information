---
aliases:
  - ELEC 2400 differentiator
  - ELEC2400 differentiator
  - HKUST ELEC 2400 differentiator
  - HKUST ELEC2400 differentiator
  - differentiator
tags:
  - flashcard/active/special/academia/HKUST/ELEC_2400/differentiator
  - language/in/English
---

# differentiator

A differentiator's output is proportional to the slope of its input voltage, not to its level.

---

Flashcards for this section are as follows:

- what does an operational amplifier differentiator report about its input, and what two parts set that report? ::@:: The rate of change of the input voltage, set by a capacitor in the input path and a resistor in the feedback path.
- a differentiator has gain $A_{cl} = -j\omega C_1R$: what output follows from an input that rises steadily at $10\text{ V/s}$, from a fast edge, and from a level that never moves, with $C_1 = 0.05\ \mu\text{F}$ and $R = 10\text{ k}\Omega$? ::@:: The steady rise gives a constant $-C_1R\cdot 10\text{ V/s} = -5\text{ V}$; the fast edge gives a larger value in proportion to its own slope; the level that never moves gives $0\text{ V}$.

## from the inverting amplifier

The [inverting amplifier](inverting%20amplifier.md) has gain $-\frac{R_2}{R_1}$. With a capacitor in place of $R_1$, the input impedance becomes $\frac{1}{j\omega C_1}$, so the gain is $A_{cl} = -j\omega C_1 R_2$, zero at DC and rising with frequency.

![operational amplifier differentiator: the input source reaches the inverting input through the capacitor C 1, the resistor R returns from the output to that node while the non-inverting input is grounded, and one current I runs through both](attachments/differentiator.svg)

---

Flashcards for this section are in the following format:

- an inverting amplifier's input resistor $R_1$ is replaced by a capacitor $C_1$ while $R_2$ stays in the feedback path; what is the gain $A_{cl}$, and what does it become at DC? ::@:: $A_{cl} = -j\omega C_1 R_2$; at DC the frequency is zero, so the gain is zero.
- a differentiator with gain $A_{cl} = -j\omega C_1R$ takes three inputs: one that rises steadily, one that jumps fast, and one that never moves; how large is the output for each, and why? ::@:: The steady rise gives a constant output set by its slope, the fast jump gives a larger one, and the level that never moves gives nothing, because the gain grows with frequency, so faster change passes more.

## differentiator circuit

A differentiator is an inverting amplifier with the capacitor in the input path and the resistor in the feedback path. The non-inverting terminal goes to ground, so the virtual short carries that $0\text{ V}$ to the inverting terminal.

The whole input voltage falls across $C_1$, and a capacitor's current follows the rate its voltage moves: $I(t) = C_1\frac{dV_{in}(t)}{dt}$. A level that holds still drives no current, and a fast edge drives a large one.

Nothing enters the inverting terminal, so that current carries on through the feedback resistor. The drop across $R$ is $V_o = -I(t)R$, and substituting the capacitor current gives $V_o(t) = -C_1R\frac{dV_{in}(t)}{dt}$, the derivative scaled by $C_1R$. The gain magnitude grows with frequency without bound, so high-frequency noise comes out amplified with the signal.

With $R = 10\text{ k}\Omega$ and $C_1 = 0.05\ \mu\text{F}$, the time constant is $C_1R = 0.5\text{ ms}$. The input is a triangle between $1\text{ V}$ and $-1\text{ V}$. A falling edge drops that $2\text{ V}$ in $0.2\text{ ms}$, a slope of $-10{,}000\text{ V/s}$, so $V_o = -(0.05\ \mu\text{F})(10\text{ k}\Omega)\times(-10{,}000\text{ V/s}) = 5\text{ V}$. The rising edge has the opposite slope and gives $-5\text{ V}$, so the output is a square wave alternating between $5\text{ V}$ and $-5\text{ V}$ with an edge every $0.2\text{ ms}$.

---

Flashcards for this section are in the following format:

- a differentiator runs $V_{in}(t)$ through a capacitor $C_1$ into the inverting terminal of an operational amplifier, with a resistor $R$ returning from the output and the non-inverting terminal grounded; what is $V_o(t)$? ::@:: $V_o(t) = -C_1R\frac{dV_{in}(t)}{dt}$, the input's derivative scaled by $C_1R$, because the capacitor current $C_1\frac{dV_{in}}{dt}$ runs on through $R$.
- a differentiator's capacitor $C_1$ sits in the input path with the inverting terminal at $0\text{ V}$; why does a level that never moves produce no current at all? ::@:: A capacitor's current follows the rate its voltage moves, $I = C_1\frac{dV_{in}}{dt}$, and a level that holds still moves at no rate.
- a differentiator has gain magnitude $|A_{cl}| = \omega C_1R$; why does that make it amplify high-frequency noise? ::@:: The magnitude grows with frequency without bound, so the fast noise comes out larger than the slow parts of the signal.
- a differentiator has $R = 10\text{ k}\Omega$ and $C_1 = 0.05\ \mu\text{F}$, and its input falls from $1\text{ V}$ to $-1\text{ V}$ over $t = 0$ to $t = 0.2\text{ ms}$; what is $V_o$? ::@:: The slope is $\frac{-2\text{ V}}{0.2\text{ ms}} = -10{,}000\text{ V/s}$, so $V_o = -(0.05\ \mu\text{F})(10\text{ k}\Omega)\times(-10{,}000\text{ V/s}) = 5\text{ V}$.
- a differentiator turns a triangle between $1\text{ V}$ and $-1\text{ V}$ into what output waveform, and where do its edges fall? ::@:: A square waveform alternating between $5\text{ V}$ and $-5\text{ V}$, with an edge every $0.2\text{ ms}$, since each triangle edge has a constant slope and the two edges have opposite slopes.
- an operational amplifier differentiator: where do the capacitor $C_1$, the resistor $R$ and the non-inverting terminal connect? ::@:: $C_1$ sits in the input path, $R$ in the feedback path, and the non-inverting terminal goes to ground, so the virtual short holds the inverting terminal at $0\text{ V}$. <p> ![operational amplifier differentiator: the input source reaches the inverting input through the capacitor C 1, the resistor R returns from the output to that node while the non-inverting input is grounded, and one current I runs through both](attachments/differentiator.svg)
