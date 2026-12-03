---
aliases:
  - ELEC 2400 buffer amplifier
  - ELEC2400 buffer amplifier
  - HKUST ELEC 2400 buffer amplifier
  - HKUST ELEC2400 buffer amplifier
  - buffer amplifier
  - unity-gain buffer
  - voltage follower
tags:
  - flashcard/active/special/academia/HKUST/ELEC_2400/buffer_amplifier
  - language/in/English
---

# buffer amplifier

A buffer amplifier copies a voltage from one circuit to the next at gain one, without letting either side load the other.

---

Flashcards for this section are as follows:

- what does a buffer amplifier change about a signal, and what does it leave alone? ::@:: It changes the resistance each side sees, because its input draws no current and its output holds the voltage under load; the voltage itself passes through at gain one.

## unity-gain buffer

The source drives the non-inverting terminal, and a wire returns the output to the inverting terminal. No resistor or divider sits in that loop.

The zero-input-current rule keeps the inverting terminal drawing nothing. The virtual short pulls both terminals to one potential. The wire ties the inverting terminal to the output, so $V_- = V_{\text{out}}$ and $V_+ = V_{\text{in}}$. The virtual short then makes $V_{\text{out}} = V_{\text{in}}$.

In every other amplifier a divider decides what share of the output returns, and that share sets the gain. Here the whole output returns, so the gain is 1 and no resistor can move it.

The stage buys impedance. The source drives the operational amplifier's very high input resistance, so it supplies no current. The load hangs on the output, which holds its voltage with very low output resistance. The gain fixed at 1 is the cost: the stage copies a voltage but never scales one.

![unity-gain buffer: the source drives the non-inverting input directly and the output is wired back to the inverting input, so no feedback divider is needed](attachments/buffer_amplifier.svg)

---

Flashcards for this section are in the following format:

- the unity-gain buffer: the source drives the non-inverting terminal of an operational amplifier at $V_+\! =\! V_{\text{in}}$ and a wire returns the output to the inverting terminal, so $V_\text{out}$ makes $V_-\! =\! V_{\text{out}}$; what does the virtual short then give, and what sets the gain? ::@:: $V_{\text{out}} = V_{\text{in}}$; the whole output returns, so the gain is 1 and no resistor can move it.
- a unity-gain buffer has no resistor in its feedback loop; why does it still need no divider to hold $V_{\text{out}} = V_{\text{in}}$, and what does that cost? ::@:: The output is already tied to the inverting terminal, so the virtual short leaves nothing to choose; the cost is a gain fixed at 1, with no divider to change it.
- a unity-gain buffer's inverting terminal is wired to the output; what is the virtual short comparing $V_{\text{out}}$ with, and where does the loop settle? ::@:: It compares $V_{\text{out}}$ with itself, so the loop settles only where $V_{\text{out}}$ meets the voltage the source puts at the non-inverting terminal.
- a unity-gain buffer built from an operational amplifier: what resistances does it present to the source and to the load, and what does it do to the signal between them? ::@:: The source sees the chip's very high input resistance and supplies no current, the load sees its very low output resistance, and the signal passes through at gain 1.
- a unity-gain buffer: where does the source attach, and what returns to the inverting terminal? ::@:: The source attaches to the non-inverting terminal, and the output returns directly to the inverting terminal with no divider. <p> ![unity-gain buffer: the source drives the non-inverting input directly and the output is wired back to the inverting input, so no feedback divider is needed](attachments/buffer_amplifier.svg)

## unity-gain buffer driving a resistive load

A divider of two $1\text{ k}\Omega$ resistors off a $2\text{ V}$ source sits at $1\text{ V}$ with nothing attached. A wire would carry that $1\text{ V}$ onward, but a wire is not a buffer.

Connect a $100\ \Omega$ load straight to the divider's tap and $V_o$ moves away from $1\text{ V}$. The load sits in parallel with the lower $1\text{ k}\Omega$ resistor, so the pair is $91\ \Omega$, the divider ratio changes, and the tap falls.

Put the same load behind a unity-gain buffer and $V_o$ stays at $1\text{ V}$. No current enters the buffer, so the divider is undisturbed and its tap holds. The load current comes from the operational amplifier's internal controlled voltage source, which draws its energy from the supply rails rather than from the divider.

The buffer separates what a circuit can measure from what it can supply. The divider still has to be stiff enough to hold its own tap, and the amplifier still has to source the load current, but neither constraint reaches the other side.

---

Flashcards for this section are in the following format:

- a divider of two $1\text{ k}\Omega$ resistors off $2\text{ V}$ sits at $1\text{ V}$ unloaded; what does its tap do when a $100\ \Omega$ load connects straight to it, and what does a unity-gain buffer give under the same load? ::@:: Straight to the tap the load sits in parallel with the lower $1\text{ k}\Omega$ resistor, the ratio changes, and $V_o$ falls away from $1\text{ V}$; behind a unity-gain buffer the load leaves $V_o = 1\text{ V}$.
- a unity-gain buffer holds its output at $1\text{ V}$ under a $100\ \Omega$ load while a wire from the loaded tap cannot; where does the load current come from in each case? ::@:: The buffer draws no current at its input, so the divider stays undisturbed and the chip's own controlled voltage source supplies the load from its supply rails; a wire leaves the load to pull the tap down.
