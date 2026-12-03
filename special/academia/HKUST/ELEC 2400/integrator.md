---
aliases:
  - ELEC 2400 integrator
  - ELEC2400 integrator
  - HKUST ELEC 2400 integrator
  - HKUST ELEC2400 integrator
  - integrator
  - op amp integrator
  - operational amplifier integrator
tags:
  - flashcard/active/special/academia/HKUST/ELEC_2400/integrator
  - language/in/English
---

# integrator

An integrator adds up its input over time. Hold the input steady and the output ramps at a constant rate. A zero input leaves the output where the ramp stopped. A reset switch pulls the output back to zero.

---

Flashcards for this section are as follows:

- how does an operational amplifier integrator turn an input voltage into a running total? ::@:: The input resistor turns the input voltage into a current, the feedback capacitor gathers that current, and the output is the negative time integral of the input.

## from the inverting amplifier

The [inverting amplifier](inverting%20amplifier.md) has gain $-\frac{R_2}{R_1}$, the feedback impedance over the input impedance. Swap $R_2$ for a capacitor and the feedback impedance becomes $\frac{1}{j\omega C_1}$, so the gain is $A_{cl} = -\frac{1}{j\omega C_1 R_1}$: larger as the frequency falls, and unbounded at DC.

With the gain unbounded at DC, a steady input keeps adding to the output at a fixed rate, so the output ramps.

![operational amplifier integrator: the input source drives the inverting input through R, the capacitor C 1 returns from the output to that same node while the non-inverting input is grounded, one current I runs through both, and a reset switch sits on its own rail in parallel with C 1](attachments/integrator.svg)

---

Flashcards for this section are in the following format:

- an inverting amplifier's feedback resistor $R_2$ is replaced by a capacitor $C_1$ while $R_1$ stays in the input path; what is the gain $A_{cl}$, and what does a steady input then do to the output? ::@:: $A_{cl} = -\frac{1}{j\omega C_1 R_1}$, which is unbounded at DC, so a steady input ramps the output instead of settling at a level.

## integrator circuit

An operational amplifier with a resistor $R$ in the input path and a capacitor $C_1$ in the feedback path is an integrator. The non-inverting terminal goes to ground, so the virtual short holds the inverting terminal at $0\text{ V}$.

The whole input voltage falls across $R$, so the current $I(t) = \frac{V_{in}(t)}{R}$ follows the input rather than the output.

Nothing enters the inverting terminal, so the same current runs through the feedback capacitor. Integrate the capacitor's own relation, $I(t) = C_1\frac{dV_{c1}(t)}{dt}$, from $0$ to $t$ and the output is $V_o(t) = -\frac{1}{C_1R}\int_0^t V_{in}(\lambda)\,d\lambda + V_o(0)$. Here $V_o(0)$ is the output at $t = 0$. Apart from that constant, the output is the input's integral.

The reset switch sits in parallel with $C_1$, on a rail of its own above it. Close it and $C_1$ is shorted, so the capacitor discharges through the blade and $V_o$ drops to $0\text{ V}$. Open it again and a fresh integration starts from zero.

Without that switch the constant $V_o(0)$ is inherited rather than chosen. At zero input the output holds whatever level the last ramp reached, so every run carries the error of the ones before it.

With $R = 12.5\text{ k}\Omega$ and $C_1 = 0.1\ \mu\text{F}$, the time constant is $C_1R = 1.25\text{ ms}$. The output starts at $V_o(0) = 2\text{ V}$. An input of $5\text{ V}$ from $t = 0$ to $t = 1\text{ ms}$, then $0\text{ V}$, gives $V_o(t) = -\frac{1}{1.25\text{ ms}}\int_0^t V_{in}(\lambda)\,d\lambda + 2\text{ V}$. At $t = 1\text{ ms}$ the output reads $V_o = -4 + 2 = -2\text{ V}$. The output ramps linearly from $2\text{ V}$ down to $-2\text{ V}$ while the input is high. It flattens once the input drops to $0\text{ V}$.

---

Flashcards for this section are in the following format:

- an integrator puts a resistor $R$ in the input path and a capacitor $C_1$ in the feedback path of an operational amplifier, with the non-inverting terminal grounded; what is $V_o(t)$? ::@:: $V_o(t) = -\frac{1}{C_1R}\int_0^t V_{in}(\lambda)\,d\lambda + V_o(0)$, the input's integral scaled by $\frac{1}{C_1R}$ plus the starting level.
- an integrator's resistor $R$ sees the whole input voltage while its inverting terminal sits at $0\text{ V}$; why does that make the resistor a voltage-to-current converter? ::@:: The whole input voltage falls across $R$, so $I(t) = \frac{V_{in}(t)}{R}$ follows the input alone and does not depend on the output.
- a resistor $R$ feeds the inverting terminal of an operational amplifier and a capacitor $C_1$ returns from the output to that terminal; why does the same $I(t)$ run through both? ::@:: Nothing enters the inverting terminal, so the current the resistor delivers has nowhere to go but through the feedback capacitor.
- where does an integrator's reset switch sit, and what does closing it do to $V_o$? ::@:: In parallel with the feedback capacitor $C_1$, on a rail of its own; closing it shorts $C_1$, so the capacitor discharges through the blade and $V_o$ drops to $0\text{ V}$.
- an integrator with $R$ in the input path and $C_1$ in the feedback path has no reset switch; what becomes of the integration constant $V_o(0)$? ::@:: Nothing sets it: at zero input the output stays at the level the last ramp reached, so every run inherits the error of the runs before it.
- an integrator has $R = 12.5\text{ k}\Omega$, $C_1 = 0.1\ \mu\text{F}$ and $V_o(0) = 2\text{ V}$, with $V_{in}$ holding $5\text{ V}$ from $t = 0$ to $t = 1\text{ ms}$ then $0\text{ V}$; what is $V_o(1\text{ ms})$, and what shape does the output take? ::@:: $V_o(1\text{ ms}) = -4 + 2 = -2\text{ V}$, a linear ramp from $2\text{ V}$ down to $-2\text{ V}$ that flattens once the input drops to $0\text{ V}$.
- an operational amplifier integrator: where do the resistor $R$, the capacitor $C_1$, the reset switch and the non-inverting terminal connect? ::@:: $R$ sits in the input path, $C_1$ in the feedback path, the reset switch in parallel with $C_1$ on a rail above it, and the non-inverting terminal goes to ground, so the virtual short holds the inverting terminal at $0\text{ V}$. <p> ![operational amplifier integrator: the input source drives the inverting input through R, the capacitor C 1 returns from the output to that same node while the non-inverting input is grounded, one current I runs through both, and a reset switch sits on its own rail in parallel with C 1](attachments/integrator.svg)
