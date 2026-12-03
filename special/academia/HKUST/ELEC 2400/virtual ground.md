---
aliases:
  - ELEC 2400 virtual ground
  - ELEC2400 virtual ground
  - HKUST ELEC 2400 virtual ground
  - HKUST ELEC2400 virtual ground
  - virtual ground
  - virtual short
tags:
  - flashcard/active/special/academia/HKUST/ELEC_2400/virtual_ground
  - language/in/English
---

# virtual ground

A virtual ground is a node held at a reference potential with no wire to the reference. Negative feedback in an operational amplifier circuit makes one: it pins the inverting input to the potential the non-inverting input sits at, and the ideal device draws no current at either terminal.

---

Flashcards for this section are as follows:

- an operational amplifier circuit holds a node at $0\text{ V}$ with no wire to the reference; what is the node called, and what holds it there? ::@:: A virtual ground, held by negative feedback: the inverting input $V_-$ is pinned to the potential the non-inverting input $V_+$ sits at.
- an operational amplifier of high open-loop gain $A$ has its non-inverting input $V_+$ grounded and its output $V_o$ returned to its inverting input $V_-$: why does $V_-$ sit at $0\text{ V}$ with no wire to ground? ::@:: The feedback from $V_o$: a finite $V_o = A(V_+ - V_-)$ at high $A$ forces $V_+ - V_-$ to zero.

## virtual short and zero-input-current assumptions

The circuit is an [inverting amplifier](inverting%20amplifier.md): the source $V_s$ reaches the inverting input $V_-$ through $R_1$, $R_2$ returns from the output $V_o$ to that same input, and $V_+$ goes to ground. A device of very high open-loop gain $A$ cannot hold any difference across its inputs while its output stays finite, because $V_o = A(V_+ - V_-)$ forces $V_+ = V_-$. Its input terminals draw no current either, because an ideal device presents infinite resistance there.

The virtual short, $V_+ = V_-$, pins $V_-$ at $0\text{ V}$. The zero-input-current assumption, $I_+ = I_- = 0$, leaves $V_-$ no path for current, so $V_s$ falls entirely across $R_1$.

$R_1$ carries $I = \frac{V_s}{R_1}$, and $R_2$ carries that current to the output: $V_o = -IR_2 = -\frac{R_2}{R_1}V_s$. The gain rests on the ratio of two resistors rather than on $A$, so the input potential stops depending on the device.

Both assumptions hold only while the device stays in its linear region rather than saturating, under negative feedback that leaves $V_o$ finite. Each use of the virtual short needs its own check: $-V_{ss} < V_+, V_-, V_o < V_{dd}$.

Zero input current covers the input terminals alone. The output current $I_o$ need not be zero.

---

Flashcards for this section are as follows:

- ideal operational amplifier analysis makes two named assumptions about the input voltages $V_+$ and $V_-$ and the input currents $I_+$ and $I_-$: what are they? ::@:: The virtual short, $V_+ = V_-$, and the zero-input-current assumption, $I_+ = I_- = 0$.
- an operational amplifier runs from the supply rails $V_{dd}$ and $-V_{ss}$, its inputs sit at $V_+$ and $V_-$, and its output sits at $V_o$: under what conditions does its virtual short $V_+ = V_-$ hold? ::@:: Only in its linear region, under negative feedback that leaves $V_o$ finite, checked with $-V_{ss} < V_+, V_-, V_o < V_{dd}$.
- an operational amplifier draws the input currents $I_+$ and $I_-$ at its two input terminals and the output current $I_o$ at its output: does $I_+ = I_- = 0$ force $I_o$ to vanish as well? ::@:: No: the assumption covers the input terminals alone.
