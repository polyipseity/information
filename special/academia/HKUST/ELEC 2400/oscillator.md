---
aliases:
  - ELEC 2400 oscillator
  - ELEC2400 oscillator
  - HKUST ELEC 2400 oscillator
  - HKUST ELEC2400 oscillator
  - electronic oscillator
  - oscillator
tags:
  - flashcard/active/special/academia/HKUST/ELEC_2400/oscillator
  - language/in/English
---

# oscillator

An oscillator makes its own periodic signal from the DC supply, where an amplifier only follows an input. A double-integrator oscillator wires two [integrators](integrator.md) and an inverting amplifier into a loop. Its $R$'s and $C$'s set the frequency.

---

Flashcards for this section are as follows:

- how does an oscillator differ from an amplifier? ::@:: An oscillator makes its own periodic signal from the supply, where an amplifier only follows an input.

## double-integrator oscillator

A circuit oscillates when its loop returns a signal at the same size and in step: a loop gain of $1$ with no net phase shift. Noise starts such a loop, and nothing further drives it.

A sinusoid passes energy between two stores once per cycle, so a loop that repeats one needs two storage elements trading it back and forth. Each [integrator](integrator.md) is one: an operational amplifier with a capacitor for feedback, inverting as it integrates, so one stage turns a sinusoid into $-\frac{1}{j\omega RC}$ times itself. One stage cannot repeat a sinusoid, because its loop has a single real pole and the signal either decays or runs to a rail. Two stages make the loop second-order, but their product, $-\frac{1}{\omega^2R_1R_2C_1C_2}$, is real and negative at every frequency: closing the pair directly returns the signal inverted and still cannot sustain a wave.

The closing inverting amplifier supplies the one inversion that turns that negative product into a loop gain of $+1$ at $\omega_o$. There the closed loop holds a pair of poles on the imaginary axis.

The loop has three stages. The first is an inverting integrator: it turns $V_C(t)$ into $V_A(t) = -\frac{1}{R_1C_1}\int V_C(t)\,dt$, so $\frac{dV_A}{dt} = -\frac{V_C}{R_1C_1}$. The second integrates $V_A$ the same way: $V_B(t) = -\frac{1}{R_2C_2}\int V_A(t)\,dt$, so $\frac{dV_B}{dt} = -\frac{V_A}{R_2C_2}$.

The inverting amplifier closes the ring. Its input resistor and its feedback resistor both have value $R$, so the gain is $-\frac{R}{R} = -1$ and $V_C(t) = -V_B(t)$.

Differentiating $V_C = -V_B$ gives $\frac{dV_C}{dt} = -\frac{dV_B}{dt}$, which the first stage turns into $\frac{dV_A}{dt} = \frac{V_B}{R_1C_1}$. Differentiating the second stage instead gives $\frac{dV_A}{dt} = -R_2C_2\frac{d^2V_B}{dt^2}$. Both expressions describe the same quantity, so $-R_2C_2\frac{d^2V_B}{dt^2} = \frac{V_B}{R_1C_1}$. Moving the terms to one side gives $\frac{d^2V_B(t)}{dt^2} + \frac{1}{R_1R_2C_1C_2}V_B(t) = 0$.

The coefficient is the square of the natural frequency, so $\omega_o = \frac{1}{\sqrt{R_1R_2C_1C_2}}$.

Matching the two time constants is a design choice, not a condition. With $C_1R_1 = C_2R_2 = \tau$ the product becomes $\tau^2$, so $\omega_o = \frac{1}{\tau}$, and one $RC$ sets the frequency.

With that inversion in place the loop gain is $+\frac{1}{\omega^2R_1R_2C_1C_2}$, which at $\omega_o$ equals $1$: the loop returns its own signal unchanged. The same positive feedback underlies the comparator family, from the [Schmitt trigger](Schmitt%20trigger.md) to the square waveform generator.

The second integrator's output $V_B(t) = \alpha\cos(\omega_o t + \beta)$ is an undamped sinusoid, and nothing in the design sets its amplitude $\alpha$ or phase $\beta$: whatever starts the loop fixes both.

![double-integrator oscillator: three blocks in a ring, the voltage V C entering the first integrator, its output V A entering the second, that output V B entering the inverting amplifier, and the amplifier's output V C returning to the first integrator](attachments/oscillator_loop.svg)

---

Flashcards for this section are as follows:

- in the loop of the double-integrator oscillator, what relation does each stage impose among $V_A$, $V_B$ and $V_C$, the outputs of the first integrator, the second integrator and the inverting amplifier? ::@:: Integrator 1 gives $\frac{dV_A}{dt} = -\frac{V_C}{R_1C_1}$ and integrator 2 gives $\frac{dV_B}{dt} = -\frac{V_A}{R_2C_2}$, while the inverting amplifier gives $V_C(t) = -V_B(t)$.
- what sets the closing inverting amplifier of the double-integrator oscillator to a gain of $-1$, so that it returns $V_C(t) = -V_B(t)$? ::@:: Its input and feedback resistors both have value $R$, so its gain is $-\frac{R}{R} = -1$.
- why does a double-integrator oscillator use two integrators rather than one? ::@:: A sinusoid passes energy between two stores, and one integrator leaves a loop with a single real pole, so the signal decays or runs to a rail; two make the loop second-order.
- the two inverting integrators of a double-integrator oscillator already invert the signal twice; why does the loop need a third inverting stage of gain $-1$? ::@:: Their product is real and negative at every frequency, so the pair returns a signal inverted; the closing amplifier's $-1$ makes the loop gain $+1$ at $\omega_o$, putting the closed-loop poles on the imaginary axis.
- how do the three stage relations of the double-integrator oscillator combine into one differential equation for $V_B(t)$, the second integrator's output? ::@:: $V_C = -V_B$ gives $\frac{dV_A}{dt} = \frac{V_B}{R_1C_1}$, while the second stage gives $\frac{dV_A}{dt} = -R_2C_2\frac{d^2V_B}{dt^2}$, so $\frac{d^2V_B(t)}{dt^2} + \frac{1}{R_1R_2C_1C_2}V_B(t) = 0$.
- what natural frequency $\omega_o$ does the double-integrator oscillator settle at, in terms of its resistances $R_1$, $R_2$ and capacitances $C_1$, $C_2$? ::@:: $\omega_o = \frac{1}{\sqrt{R_1R_2C_1C_2}}$.
- what does setting $C_1R_1 = C_2R_2 = \tau$ simplify the natural frequency $\omega_o$ of the double-integrator oscillator to? ::@:: $\omega_o = \frac{1}{\tau}$, since one time constant $\tau$ then sets the frequency.
- why does the double-integrator oscillator keep running with no input at its natural frequency $\omega_o = \frac{1}{\sqrt{R_1R_2C_1C_2}}$? ::@:: Its loop gain there is $+\frac{1}{\omega_o^2R_1R_2C_1C_2} = 1$, so the loop returns its own signal unchanged.
- what form does the output $V_B(t)$ of the double-integrator oscillator's second integrator take? ::@:: $V_B(t) = \alpha\cos(\omega_o t + \beta)$, an undamped sinusoid whose amplitude $\alpha$ and phase $\beta$ are left to whatever starts the loop.
- draw the loop of the double-integrator oscillator as three boxes, starting from the input $V_C(t)$ of the first integrator: which voltage does each box take in, and which does it put out? ::@:: The first integrator takes $V_C$ and puts out $V_A$, the second takes $V_A$ and puts out $V_B$, and the inverting amplifier takes $V_B$ and returns $V_C$. Nothing enters from outside. <p> ![double-integrator oscillator: three blocks in a ring, the voltage V C entering the first integrator, its output V A entering the second, that output V B entering the inverting amplifier, and the amplifier's output V C returning to the first integrator](attachments/oscillator_loop.svg)
