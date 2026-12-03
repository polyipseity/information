---
aliases:
  - ELEC 2400 inverting amplifier
  - ELEC2400 inverting amplifier
  - HKUST ELEC 2400 inverting amplifier
  - HKUST ELEC2400 inverting amplifier
  - inverting amplifier
tags:
  - flashcard/active/special/academia/HKUST/ELEC_2400/inverting_amplifier
  - language/in/English
---

# inverting amplifier

An inverting amplifier scales its input by a fixed factor and flips its sign. Two resistors set the factor. The sign is negative because the input current crosses a node held at ground potential and leaves through the output side.

---

Flashcards for this section are as follows:

- an inverting amplifier takes $V_{\text{in}}$ through $R_1$ into the inverting terminal of an operational amplifier, returns $R_2$ from the output to that terminal, and grounds the non-inverting terminal; what is its closed-loop gain $A_{cl} = V_{\text{out}}/V_{\text{in}}$? ::@:: $A_{cl} = -\frac{R_2}{R_1}$, the feedback resistance over the input resistance.
- an inverting amplifier's closed-loop gain $A_{cl} = -\frac{R_2}{R_1}$ is negative; what does that sign say the output does? ::@:: The output moves opposite to the input: a rise at the input produces a fall at the output, larger by the factor $\frac{R_2}{R_1}$.

## inverting circuit

The source drives $V_{\text{in}}$ through $R_1$ into the inverting terminal. $R_2$ returns from the output to that terminal, and the non-inverting terminal goes to ground.

Two ideal rules apply: the zero-input-current rule keeps either terminal from drawing current, and the virtual short holds both at one potential. Grounding the non-inverting terminal pins the inverting terminal at $0\text{ V}$ too, a [virtual ground](virtual%20ground.md): ground potential with no wire to ground.

The inverting terminal is at $0\text{ V}$, so the whole input voltage falls across $R_1$ and $R_1$ carries $I = \frac{V_{\text{in}}}{R_1}$. No current enters that terminal, so the current continues through $R_2$.

$R_2$ runs from the $0\text{ V}$ node to the output, and the current flows from the node towards the output. The output sits one $R_2$ drop below the node: $V_{\text{out}} = 0 - IR_2 = -\frac{R_2}{R_1}V_{\text{in}}$. That is the gain $A_{cl} = -\frac{R_2}{R_1}$. Its transfer characteristic is a line through the origin of slope $A_{cl}$, held at $V_{dd}$ above and at $-V_{ss}$ below.

The source drives $R_1$ into a virtual ground, so it sees $R_1$ itself and supplies $\frac{V_{\text{in}}}{R_1}$. In exchange the gain can fall below 1, and the node stays at $0\text{ V}$ where branch currents add, which the weighted sum of the [summing amplifier](summing%20amplifier.md) rests on.

A finite open-loop gain $A_V$ leaves a shortfall. The model $V_{\text{out}} = A_V(V_+ - V_-)$, the grounded input $V_+ = 0$ and the current law at the inverting terminal give $K_F = \frac{V_{\text{out}}}{V_{\text{in}}} = -\frac{1 - \left[\frac{R_1}{R_1 + R_2}\right]}{\frac{1}{A_V} + \left[\frac{R_1}{R_1 + R_2}\right]}$. The limit $A_V \to \infty$ removes the $\frac{1}{A_V}$ term, leaving $-\frac{R_2}{R_1}$.

One current runs through both paths, so each drop is that current times its impedance. The two drops stand in the ratio of the impedances: $A_{cl} = -\frac{Z_2}{Z_1}$.

Swapping one path gives the two calculus stages. A capacitor in the feedback path makes $Z_2 = \frac{1}{j\omega C_1}$, so $A_{cl} = -\frac{1}{j\omega C_1 R_1}$. Its magnitude falls as the frequency rises: an [integrator](integrator.md). A capacitor in the input path makes $Z_1 = \frac{1}{j\omega C_1}$, so $A_{cl} = -j\omega C_1 R_2$. Its magnitude rises with frequency: a [differentiator](differentiator.md). Only the two paths change; the wiring stays.

![inverting amplifier: the source drives the inverting input through R 1, the feedback resistor R 2 returns from the output to the same node, and the non-inverting input is grounded](attachments/inverting_amplifier.svg)

---

Flashcards for this section are in the following format:

- the inverting amplifier: $V_{\text{in}}$ reaches the inverting terminal of an operational amplifier through $R_1$, $R_2$ returns from the output to that terminal, and the non-inverting terminal is grounded; what is $V_-$ while the device stays in its linear region? ::@:: $V_+ = 0$ and the virtual short give $V_- = 0$: the inverting terminal holds ground potential without a wire to ground, which is a virtual ground.
- the inverting amplifier: why does the same current run through $R_1$ and $R_2$? ::@:: The source drives $R_1$ into the $0\text{ V}$ terminal, so $R_1$ carries $\frac{V_{\text{in}}}{R_1}$, and the zero-input-current rule leaves that current no path but the feedback resistor.
- the inverting amplifier: $R_1$ carries $I = \frac{V_{\text{in}}}{R_1}$ into a node at $0\text{ V}$ and $R_2$ carries it out to the output; why does the output sit below the node? ::@:: The current flows from the node towards the output, so $V_{\text{out}} = 0 - IR_2 = -\frac{R_2}{R_1}V_{\text{in}}$: the output is the input scaled by $\frac{R_2}{R_1}$ and reversed.
- an inverting amplifier with $R_1$ and $R_2$: what does the source have to supply, and what does that buy? ::@:: It drives $R_1$ into a virtual ground, so it sees $R_1$ and supplies $\frac{V_{\text{in}}}{R_1}$; in exchange the gain can fall below 1 and the shared node stays at $0\text{ V}$.
- an inverting amplifier's two paths carry impedances $Z_1$ and $Z_2$ instead of resistors; why is its gain $-Z_2/Z_1$? ::@:: One current runs through both paths, so each drop is that current times its impedance and the two drops stand in the ratio of the impedances.
- an inverting amplifier with $R_1$ in the input path has a capacitor $C_1$ in the feedback path instead of $R_2$; what does the circuit become, and what is its gain? ::@:: An integrator, with $A_{cl} = -\frac{1}{j\omega C_1 R_1}$, a magnitude that falls as the frequency rises.
- an inverting amplifier with $R_2$ in the feedback path has a capacitor $C_1$ in the input path instead of $R_1$; what does the circuit become, and what is its gain? ::@:: A differentiator, with $A_{cl} = -j\omega C_1 R_2$, a magnitude that rises with frequency.
- an inverting amplifier feeds $V_{\text{in}}$ through $R_1$ into the inverting terminal of an operational amplifier with open-loop gain $A_V$, returns $R_2$ from the output to that terminal, and grounds the non-inverting terminal; what is $K_F = \frac{V_{\text{out}}}{V_{\text{in}}}$, and what does it become as $A_V \to \infty$? ::@:: $K_F = -\frac{1 - \left[\frac{R_1}{R_1 + R_2}\right]}{\frac{1}{A_V} + \left[\frac{R_1}{R_1 + R_2}\right]}$, which becomes $-\frac{R_2}{R_1}$ as $A_V \to \infty$.
- an inverting amplifier with a gain of $-\frac{R_2}{R_1}$: which terminal takes the source $V_{\text{in}}$, which takes ground, and where does $R_2$ return? ::@:: The source reaches the inverting terminal through $R_1$, the non-inverting terminal is grounded, and $R_2$ returns from the output to the inverting terminal. <p> ![inverting amplifier: the source drives the inverting input through R 1, the feedback resistor R 2 returns from the output to the same node, and the non-inverting input is grounded](attachments/inverting_amplifier.svg)

## inverting amplifier with parallel feedback

The feedback resistor need not be one part: two resistors in parallel behave as their equivalent. Take $V_s$ through $1\text{ k}\Omega$ into the inverting terminal. Return $6\text{ k}\Omega$ in parallel with $3\text{ k}\Omega$ from the output to that terminal; the pair is an equivalent $2\text{ k}\Omega$. The gain is $A_{cl} = -\frac{6\text{ k}\Omega \parallel 3\text{ k}\Omega}{1\text{ k}\Omega} = -2$, so $V_s = 1\text{ V}$ gives $V_o = -2\text{ V}$. A $V_s(t) = \sin(2\pi 50t)\text{ V}$ input gives $V_o(t) = -2\sin(2\pi 50t)\text{ V}$, a sine swinging between $2\text{ V}$ and $-2\text{ V}$.

![inverting amplifier with parallel feedback: the source drives the inverting input through a 1 kilohm resistor, a 6 kilohm resistor and a 3 kilohm resistor in parallel return from the output to the same node, and the non-inverting input is grounded](attachments/inverting_parallel_feedback.svg)

---

Flashcards for this section are in the following format:

- an inverting amplifier returns $6\text{ k}\Omega$ in parallel with $3\text{ k}\Omega$ from the output to the inverting terminal and takes $V_s$ through $1\text{ k}\Omega$; what is its gain, and what outputs follow from $V_s = 1\text{ V}$ and $V_s(t) = \sin(2\pi 50t)\text{ V}$? ::@:: $A_{cl} = -\frac{6\text{ k}\Omega \parallel 3\text{ k}\Omega}{1\text{ k}\Omega} = -2$, so $V_o = -2\text{ V}$ and $V_o(t) = -2\sin(2\pi 50t)\text{ V}$, swinging between $2\text{ V}$ and $-2\text{ V}$.
- an inverting amplifier returns $6\text{ k}\Omega$ in parallel with $3\text{ k}\Omega$ from the output to the inverting terminal; what single resistance does the gain see, and why? ::@:: Their parallel equivalent, $6\text{ k}\Omega \parallel 3\text{ k}\Omega = 2\text{ k}\Omega$: the pair carries one current from the output to the inverting terminal, so it behaves as one resistor.
- an inverting amplifier takes $V_s$ through $1\text{ k}\Omega$ into the inverting terminal and returns a split feedback path from the output; which resistors return, and what do they stand in for? ::@:: $6\text{ k}\Omega$ and $3\text{ k}\Omega$ in parallel return from the output to that node, standing in for one $2\text{ k}\Omega$ feedback resistor. <p> ![inverting amplifier with parallel feedback: the source drives the inverting input through a 1 kilohm resistor, a 6 kilohm resistor and a 3 kilohm resistor in parallel return from the output to the same node, and the non-inverting input is grounded](attachments/inverting_parallel_feedback.svg)
