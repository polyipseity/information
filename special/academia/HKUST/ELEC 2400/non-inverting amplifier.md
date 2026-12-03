---
aliases:
  - ELEC 2400 non-inverting amplifier
  - ELEC2400 non-inverting amplifier
  - HKUST ELEC 2400 non-inverting amplifier
  - HKUST ELEC2400 non-inverting amplifier
  - non-inverting amplifier
  - noninverting amplifier
tags:
  - flashcard/active/special/academia/HKUST/ELEC_2400/non-inverting_amplifier
  - language/in/English
---

# non-inverting amplifier

A non-inverting amplifier multiplies its input without turning the signal around. Its gain is one plus the ratio of two resistors, so it never falls below one. A divider off the output sets that ratio by returning a share of it to the inverting terminal.

---

Flashcards for this section are as follows:

- a non-inverting amplifier drives $V_{\text{in}}$ into the non-inverting terminal of an operational amplifier, drops $R_1$ from the inverting terminal to ground, and returns $R_2$ from the output to that terminal; what is its closed-loop gain $A_{cl} = V_{\text{out}}/V_{\text{in}}$, and why can it never attenuate? ::@:: $A_{cl} = 1 + \frac{R_2}{R_1}$, which is one plus a non-negative ratio, so the output always at least equals the input.
- a non-inverting amplifier has gain $A_{cl} = 1 + \frac{R_2}{R_1}$; what does the $1$ in that expression stand for? ::@:: The input reaching the output through the non-inverting terminal with nothing taken off; anything above one comes from the divider feeding back only a fraction of $V_{\text{out}}$.

## non-inverting circuit

The input $V_{\text{in}}$ drives the non-inverting terminal directly. $R_1$ drops from the inverting terminal to ground, and $R_2$ returns from the output to that terminal, so the loop is negative feedback.

The virtual short holds both terminals at one potential, so $V_- = V_{\text{in}}$. The zero-input-current rule leaves the inverting terminal drawing nothing, so $R_1$ and $R_2$ must carry the same current.

That current runs from the output, through $R_2$, past the inverting terminal, through $R_1$, into ground. $R_1$ carries it down a drop of $V_{\text{in}}$ to ground, so the current is $\frac{V_{\text{in}}}{R_1}$. $R_2$ adds its own drop of $\frac{V_{\text{in}}}{R_1}R_2$ on top: $V_{\text{out}} = V_{\text{in}} + \frac{R_2}{R_1}V_{\text{in}} = \left(1 + \frac{R_2}{R_1}\right)V_{\text{in}}$.

The same result reads off the divider without tracing a current. $R_1$ and $R_2$ span from ground up to the output with the inverting terminal as the tap between them. A tap sits at $\frac{R_1}{R_1+R_2}$ of the voltage it hangs from. The virtual short puts that tap at $V_{\text{in}}$, and solving $\frac{R_1}{R_1+R_2}V_{\text{out}} = V_{\text{in}}$ gives the same $1 + \frac{R_2}{R_1}$.

Two external resistors set the gain, and they can be chosen more precisely than a gain buried inside the chip. The operational amplifier's imperfections drop out of the result. The cost is a gain of one plus a ratio, which can never fall below one, so anything that has to attenuate needs the [inverting amplifier](inverting%20amplifier.md) instead. The signal meets the chip's very high input resistance at the non-inverting terminal, so the source draws nothing.

![non-inverting amplifier: the input drives the non-inverting input, and the divider of R 2 above R 1 tapped off the output feeds the inverting input](attachments/non_inverting_amplifier.svg)

---

Flashcards for this section are in the following format:

- the non-inverting amplifier: $V_{\text{in}}$ drives the non-inverting terminal of an operational amplifier, $R_1$ runs from the inverting terminal to ground, and $R_2$ returns from the output to that terminal; why must $R_1$ and $R_2$ carry the same current? ::@:: The inverting terminal draws nothing under the zero-input-current rule. So the current through $R_1$ has no path but $R_2$.
- the non-inverting amplifier: $V_+ = V_{\text{in}}$, $R_1$ drops from the inverting terminal to ground carrying $\frac{V_{\text{in}}}{R_1}$, and $R_2$ returns from the output to that terminal; what is $V_{\text{out}}$? ::@:: $V_{\text{out}} = V_{\text{in}} + \frac{R_2}{R_1}V_{\text{in}} = \left(1 + \frac{R_2}{R_1}\right)V_{\text{in}}$. The $R_2$ drop sits on top of the $R_1$ drop.
- the non-inverting amplifier: $R_1$ and $R_2$ span from ground to $V_{\text{out}}$ with the inverting terminal as the tap; how does reading the gain off that divider avoid tracing a current? ::@:: The tap sits at $\frac{R_1}{R_1+R_2}V_{\text{out}}$, and the virtual short puts it at $V_{\text{in}}$. Solving $\frac{R_1}{R_1+R_2}V_{\text{out}} = V_{\text{in}}$ then gives $A_{cl} = 1 + \frac{R_2}{R_1}$.
- a non-inverting amplifier with gain $A_{cl} = 1 + \frac{R_2}{R_1}$: what does the arrangement buy, and what does it cost? ::@:: The signal meets the chip's very high input resistance at the non-inverting terminal, so the source draws nothing. The cost is a gain that never falls below one, so attenuating needs the inverting amplifier.
- a non-inverting amplifier's gain $A_{cl} = 1 + \frac{R_2}{R_1}$ rests on two resistors; what sets the gain, and why does that leave the device's imperfections out of it? ::@:: Two external resistors set it. They can be chosen far more precisely than a gain buried inside the chip, so the device's imperfections drop out.
- a non-inverting amplifier built on an ideal operational amplifier has $R_1 = 2\text{ k}\Omega$ and $R_2 = 4\text{ k}\Omega$; what is its gain, and what outputs follow from $V_s = 2\text{ V}$ and $V_s(t) = 2\sin(2\pi 50t)\text{ V}$? ::@:: The gain is $1 + \frac{4\text{ k}\Omega}{2\text{ k}\Omega} = 3$. So $V_o = 6\text{ V}$ and $V_o(t) = 6\sin(2\pi 50t)\text{ V}$.
- a non-inverting amplifier takes $V_s = 1\text{ V}$ at its non-inverting terminal, with $100\ \Omega$ from the inverting terminal to ground, $400\ \Omega$ from the output to that terminal, and a $2\text{ k}\Omega$ load; what are the divider current, $V_o$, and the load current? ::@:: The divider carries $I_1 = \frac{1\text{ V}}{100\ \Omega} = 10\text{ mA}$ through both resistors. So $V_o = \left(1 + \frac{400\ \Omega}{100\ \Omega}\right)\times 1\text{ V} = 5\text{ V}$, and the load takes $\frac{5\text{ V}}{2\text{ k}\Omega} = 2.5\text{ mA}$.
- a non-inverting amplifier with $R_1$ to ground and $R_2$ from the output to the inverting terminal: which terminal receives the signal, and where does the feedback divider tap sit? ::@:: The signal enters the non-inverting terminal. The divider of $R_2$ above $R_1$ taps a fraction of the output back to the inverting terminal. <p> ![non-inverting amplifier: the input drives the non-inverting input, and the divider of R 2 above R 1 tapped off the output feeds the inverting input](attachments/non_inverting_amplifier.svg)
