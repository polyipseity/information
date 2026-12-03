---
aliases:
  - quantum tunneling
  - quantum tunnelling
  - tunnel effect
  - tunnelling
tags:
  - flashcard/active/special/academia/HKUST/PHYS_2022/quantum_tunnelling
  - language/in/English
---

# quantum tunnelling

Quantum tunnelling is the escape of a particle through a barrier it lacks the energy to surmount. Classically the particle reflects; quantum mechanically its wave function decays exponentially inside the barrier yet emerges nonzero on the far side, so a small but finite transmission probability remains. Tunnelling is routine at atomic scales and unobservable for everyday objects, because the probability depends exponentially on barrier width and particle mass. A scanning tunnelling microscope exploits that dependence: it holds a sharp tip a nanometre above a conducting surface and reads the tunnelling current as a measure of distance, as described in [scanning probe microscopes](scanning%20probe%20microscopes.md).

---

Flashcards for this section are as follows:

- what quantum tunnelling is for a barrier with $E < V_0$ ::@:: The passage of a particle through a barrier with $E < V_0$, possible because its wave function decays exponentially inside the barrier yet stays nonzero on the far side.
- the classical verdict on a barrier with $E < V_0$ ::@:: Total reflection: the particle never crosses. Tunnelling is the quantum exception.

## rectangular barrier

### wave function inside the barrier

For a rectangular barrier of height $V_0$ and width $L$, region II ($0 < x < L$) carries $V = V_0$, so the time-independent Schrödinger equation reads $-\frac{\hbar^2}{2m}\frac{d^2\psi}{dx^2} + V_0\psi = E\psi$ there and rearranges to $\frac{d^2\psi}{dx^2} = \frac{2m(V_0 - E)}{\hbar^2}\psi$. A trial exponential $\psi = e^{\lambda x}$ satisfies that equation only when $\lambda^2 = 2m(V_0 - E)/\hbar^2$, so $\lambda = \pm\kappa$ with $\kappa = \sqrt{2m(V_0 - E)}/\hbar$. The general solution is then $\psi_{\mathrm{II}} = Ce^{\kappa x} + De^{-\kappa x}$, and for $E < V_0$ those are a decaying and a growing exponential rather than the oscillations of an allowed region. Regions I and III keep $\psi$ sinusoidal. Decay of that kind is what binds states in the [finite potential well](finite%20potential%20well.md); here it carries flux from one side of the barrier to the other.

The uncertainty principle explains why the barrier leaks at all. Across the interval $\Delta x = 1/\kappa$, where the density has fallen to $e^{-2}$, the momentum spread is $\Delta p \gtrsim \hbar\kappa$. The kinetic energy that spread allows, $(\Delta p)^2/2m$, reaches $(\hbar\kappa)^2/2m = V_0 - E$, exactly the deficit the barrier represents.

---

Flashcards for this section are as follows:

- the decay constant $\kappa$ inside a barrier ::@:: $\kappa = \sqrt{2m(V_0 - E)}/\hbar$, giving $\psi_{\mathrm{II}} = Ce^{\kappa x} + De^{-\kappa x}$, exponential rather than oscillatory for $E < V_0$.
- how tunnelling and finite-well binding share the decay constant $\sqrt{2m(V_0-E)}/\hbar$ ::@:: Both decay exponentially in a classically forbidden region, so the bound states of a well fall off outside its walls with the same $\sqrt{2m(V_0-E)}/\hbar$.
- the rearranged form of $-\frac{\hbar^2}{2m}\psi'' + V_0\psi = E\psi$ inside a barrier ::@:: With $V = V_0$ throughout, the equation rearranges to $\psi'' = 2m(V_0 - E)\psi/\hbar^2$.
- what the trial $\psi = e^{\lambda x}$ requires inside a barrier ::@:: Substitution into $\psi'' = 2m(V_0 - E)\psi/\hbar^2$ forces $\lambda^2 = 2m(V_0 - E)/\hbar^2$, so $\lambda = \pm\kappa$ with $\kappa = \sqrt{2m(V_0 - E)}/\hbar$.
- the minimum kinetic energy the uncertainty principle allows inside a barrier, at $\Delta x = 1/\kappa$ ::@:: Confined to $\Delta x = 1/\kappa$ the spread is $\Delta p \gtrsim \hbar\kappa$, so $K_{\min} = (\hbar\kappa)^2/2m = V_0 - E$, exactly the energy deficit.

### transmission probability

A rectangular barrier of height $V_0$ and width $L$ has potential zero for $x < 0$, $V_0$ across $0 < x < L$, and zero again for $x > L$. A particle arrives from the left with energy $E < V_0$. Region I is the approach side, where the particle travels toward the barrier and is partly reflected off it. Region II is the classically forbidden interior. Region III is the far side, free again at the same potential as region I. Nothing travels back from region III, because no wave is incident from the right.

![the potential of a rectangular barrier from x = 0 to x = L at height V0, with the particle's level E drawn below the barrier top, and the wave oscillating in region I, decaying exponentially across region II and oscillating again, more weakly, in region III](attachments/rectangular_barrier_regions.svg)

Three regions carry three wave functions. For $x < 0$ the wave is incident plus reflected, $\psi_{\mathrm I} = e^{ikx} + re^{-ikx}$, with $k = \sqrt{2mE}/\hbar$. For $0 < x < L$ the wave is the decaying and growing pair from the [wave function inside the barrier](#wave%20function%20inside%20the%20barrier) section, $\psi_{\mathrm{II}} = Ae^{-\kappa x} + Be^{\kappa x}$, with $\kappa = \sqrt{2m(V_0 - E)}/\hbar$. For $x > L$ only a transmitted wave remains, $\psi_{\mathrm{III}} = te^{ikx}$, on the same $k$ as region I because the potential is the same there.

Both $\psi$ and its slope are continuous at each barrier edge, so matching at $x = 0$ and $x = L$ produces four equations. At $x = 0$ the two conditions are $1 + r = A + B$ from $\psi$ and $ik(1 - r) = \kappa(-A + B)$ from $\psi'$. At $x = L$ the two conditions are $Ae^{-\kappa L} + Be^{\kappa L} = te^{ikL}$ from $\psi$ and $\kappa(-Ae^{-\kappa L} + Be^{\kappa L}) = ikte^{ikL}$ from $\psi'$.

Eliminating $r$, $A$, and $B$ from the four equations leaves the transmitted amplitude $t = \frac{4k\kappa e^{-ikL}}{(k + i\kappa)^2 e^{-\kappa L} - (k - i\kappa)^2 e^{\kappa L}}$.

The transmission probability is $T = |t|^2$. Regions I and III share the same potential, so the incident and transmitted waves have equal speeds and no velocity prefactor appears. Evaluating $|t|^2$ leaves a difference of exponentials in the denominator, which the identity $e^{\kappa L} - e^{-\kappa L} = 2\sinh(\kappa L)$ rewrites as a hyperbolic sine, reducing $T$ to the closed form $T = \left[1 + \frac{V_0^2\sinh^2(\kappa L)}{4E(V_0 - E)}\right]^{-1}$.

For a thick or high barrier, $\kappa L \gg 1$, the hyperbolic sine grows exponentially and $T$ collapses to $T \approx 16\frac{E}{V_0}\left(1 - \frac{E}{V_0}\right)e^{-2\kappa L}$. The exponent needs no algebra: inside the barrier the wave decays as $e^{-\kappa x}$, so between entry and exit it shrinks by a factor $e^{-\kappa L}$, and the transmitted probability, the square of the amplitude, carries $e^{-2\kappa L}$. Doubling the width $L$ squares the transmission, and heavier particles are suppressed through $\kappa \propto \sqrt{m}$, so prefactors matter little beside that exponential. Width suppresses tunnelling more strongly than height: in the exponent, $L$ sits directly while the height enters only through the square root in $\kappa = \sqrt{2m(V_0 - E)}/\hbar$.

---

Flashcards for this section are as follows:

- the potential shape of a rectangular barrier of height $V_0$ and width $L$, and the role of each region ::@:: The potential is zero for $x < 0$, $V_0$ across $0 < x < L$, and zero again for $x > L$. Region I is the free-motion approach side, where the particle travels toward the barrier and is partly reflected. Region II is the classically forbidden interior, where $E < V_0$ rules out real oscillation and only exponential decay or growth can appear. Region III is the free-motion far side, at the same potential as region I, carrying only the transmitted wave.
- why region III of a rectangular barrier carries no leftward-moving reflected term ::@:: No wave is incident from the right, so nothing travels back from region III.
- the matching condition on $\psi$ at $x = 0$ ::@:: $1 + r = A + B$, matching $\psi_{\mathrm I}$ to $\psi_{\mathrm{II}}$ at the left barrier edge.
- the matching condition on $\psi'$ at $x = 0$ ::@:: $ik(1 - r) = \kappa(-A + B)$, matching $\psi'_{\mathrm I}$ to $\psi'_{\mathrm{II}}$ at the left barrier edge.
- the matching condition on $\psi$ at $x = L$ ::@:: $Ae^{-\kappa L} + Be^{\kappa L} = te^{ikL}$, matching $\psi_{\mathrm{II}}$ to $\psi_{\mathrm{III}}$ at the right barrier edge.
- the matching condition on $\psi'$ at $x = L$ ::@:: $\kappa(-Ae^{-\kappa L} + Be^{\kappa L}) = ikte^{ikL}$, matching $\psi'_{\mathrm{II}}$ to $\psi'_{\mathrm{III}}$ at the right barrier edge.
- where $\sinh(\kappa L)$ in the closed form for $T$ comes from ::@:: The identity $e^{\kappa L} - e^{-\kappa L} = 2\sinh(\kappa L)$ rewrites the difference of exponentials in the denominator of $|t|^2$.
- the transmission probability $T$ in terms of the transmitted amplitude $t$ ::@:: $T = |t|^2$, with no velocity prefactor because the incident and transmitted waves have equal speeds in regions I and III.
- the exact transmission probability $T$ of a rectangular barrier ::@:: $T = \left[1 + \frac{V_0^2 \sinh^2(\kappa L)}{4E(V_0 - E)}\right]^{-1}$.
- the thick-barrier approximation to $T$ when $\kappa L \gg 1$ ::@:: $T \approx 16\frac{E}{V_0}\left(1 - \frac{E}{V_0}\right)e^{-2\kappa L}$.
- what dominates the barrier-width dependence of $T$ ::@:: The exponential factor $e^{-2\kappa L}$ with $\kappa = \sqrt{2m(V_0-E)}/\hbar$; doubling $L$ squares the suppression.
- the factor by which the tunnelling amplitude shrinks in crossing a barrier of width $L$ ::@:: The wave decays as $e^{-\kappa x}$ inside the barrier, so entry to exit multiplies the amplitude by $e^{-\kappa L}$.
- why the transmitted probability carries $e^{-2\kappa L}$ rather than $e^{-\kappa L}$ ::@:: Probability is the amplitude squared, so the amplitude factor $e^{-\kappa L}$ becomes the probability factor $e^{-2\kappa L}$.
- whether barrier width or barrier height suppresses tunnelling through $e^{-2\kappa L}$ more strongly, and why ::@:: Width: $L$ sits in $e^{-2\kappa L}$ directly while the height enters only through $\kappa \propto \sqrt{V_0 - E}$, so widening the barrier suppresses $T$ faster than raising it.
- ![the potential of a rectangular barrier from x = 0 to x = L at height V0, with the particle's level E drawn below the barrier top, and the wave oscillating in region I, decaying exponentially across region II and oscillating again, more weakly, in region III](attachments/rectangular_barrier_regions.svg) ::@:: A barrier of height $V_0$ running from $x = 0$ to $x = L$ between two free regions, with $E$ below its top; $\psi$ oscillates in regions I and III and decays exponentially in region II, so the wave beyond is the smaller. <!-- check: ignore-line[two_sided_calc_warning]: conceptual -->
- draw the rectangular barrier of the tunnelling problem, marking its height, its width and its three regions ::@:: A barrier of height $V_0$ between $x = 0$ and $x = L$ with the level $E$ under its top, region I on the approach side, region II inside and region III beyond, the wave oscillating either side while it decays across the barrier. <p> ![the potential of a rectangular barrier from x = 0 to x = L at height V0, with the particle's level E drawn below the barrier top, and the wave oscillating in region I, decaying exponentially across region II and oscillating again, more weakly, in region III](attachments/rectangular_barrier_regions.svg) <!-- check: ignore-line[two_sided_calc_warning]: conceptual -->

### energy above the barrier

With $E > V_0$ nothing is forbidden: the wave number inside, $k_{\mathrm{II}} = \sqrt{2m(E - V_0)}/\hbar$, is real, so the wave function oscillates through the barrier. The incoming wave $Ae^{ik_{\mathrm I}x}$ partly reflects as $Be^{-ik_{\mathrm I}x}$ and partly crosses to emerge as $Fe^{ik_{\mathrm I}x}$ on the far side. The two probabilities are $R = |B|^2/|A|^2$ and $T = |F|^2/|A|^2$, and every particle is either reflected or transmitted, so $R + T = 1$.

Matching $\psi$ and its slope at both edges gives the transmission probability $T = \left[1 + \frac{V_0^2\sin^2(k_{\mathrm{II}}L)}{4E(E - V_0)}\right]^{-1}$, and perfect transmission occurs only at $k_{\mathrm{II}}L = n\pi$, where the round trip $2L$ is a whole number of interior wavelengths, $2L = n\lambda_{\mathrm{II}}$. The piece reflected off the far edge then returns to cancel the piece reflected at the near edge.

Classical mechanics allows no reflection for $E > V_0$ and total reflection for $E < V_0$. Quantum mechanics gives almost total transmission for $E \gg V_0$ and almost complete reflection for $E \ll V_0$, and where $E$ is comparable to $V_0$ the reflection oscillates with energy in a way no classical account predicts.

---

Flashcards for this section are as follows:

- the wave number of a particle with $E > V_0$ inside a barrier of height $V_0$ ::@:: $k_{\mathrm{II}} = \sqrt{2m(E - V_0)}/\hbar$, a real number, so the wave function oscillates through the barrier instead of decaying.
- the constraint on the reflection and transmission probabilities $R = |B|^2/|A|^2$ and $T = |F|^2/|A|^2$ of a rectangular barrier ::@:: $R + T = 1$, because every particle is either reflected or transmitted.
- the transmission probability through a barrier of height $V_0$ and width $L$ when $E > V_0$ ::@:: $T = \left[1 + \frac{V_0^2\sin^2(k_{\mathrm{II}}L)}{4E(E - V_0)}\right]^{-1}$ with $k_{\mathrm{II}} = \sqrt{2m(E - V_0)}/\hbar$.
- when a barrier of height $V_0$ and width $L$ transmits perfectly ::@:: At $k_{\mathrm{II}}L = n\pi$, where the round trip $2L = n\lambda_{\mathrm{II}}$: the far-edge reflection returns to cancel the near-edge one, so $R = 0$.
- the classical and quantum verdicts at a barrier for $E \gg V_0$ and $E \ll V_0$ ::@:: Classically, no reflection for $E > V_0$ and total reflection for $E < V_0$; quantum mechanically, near-total transmission for $E \gg V_0$, near-total reflection for $E \ll V_0$, and oscillating reflection where $E \sim V_0$.

## resonant transmission through a well

Turn the barrier into a well, $V = -V_0$ across $0 < x < L$ and zero outside, and a particle with $E > 0$ is accelerated through the region instead of held out of it. Reflection still occurs at each edge, and the wavelength inside the well is shorter than outside. When $L$ holds a whole or half number of those interior wavelengths, the reflection from the far edge returns out of step with the one from the near edge, so the two cancel and transmission approaches 1; at other widths they reinforce and almost the whole wave comes back.

---

Flashcards for this section are as follows:

- what makes a potential well of width $L$ almost transparent at particular wavelengths ::@:: The wavelength inside is shorter than outside; when $L$ holds a whole or half number of interior wavelengths the far-edge reflection returns out of step with the near-edge one, the reflections cancel, and $T$ approaches 1.

## applications

### macroscopic and microscopic estimates

A 500 kg lion facing a barrier half a metre wide has $V_0 = mgH$ at five metres and $E = mgh$ at three metres, so the height difference is $H - h = 2\ \mathrm{m}$. The barrier exceeds the lion's energy by $V_0 - E = mg(H - h) = 500\ \mathrm{kg} \times 9.8\ \mathrm{m/s^2} \times 2\ \mathrm{m} \approx 10^4\ \mathrm{J}$. The decay constant inside the barrier follows as $\kappa = \frac{\sqrt{2m(V_0 - E)}}{\hbar} \approx \frac{\sqrt{2 \times 500 \times 10^4}}{1.055 \times 10^{-34}} \approx 3 \times 10^{37}\ \mathrm{m^{-1}}$. With $L = 0.5\ \mathrm{m}$ the exponent reaches $\kappa L \approx 1.5 \times 10^{37}$, so $e^{-2\kappa L}$ underflows any scale and $T$ rounds to zero in any finite decimal representation.

Replace the lion by an electron, $m \approx 10^{-30}$ kg, with $E = 1$ eV and $V_0 = 5$ eV, so the barrier exceeds the electron's energy by $V_0 - E = 4\ \mathrm{eV} \approx 6.4 \times 10^{-19}\ \mathrm{J}$. The decay constant is then $\kappa = \frac{\sqrt{2 \times 10^{-30} \times 6.4 \times 10^{-19}}}{1.055 \times 10^{-34}} \approx 1.1 \times 10^{10}\ \mathrm{m^{-1}}$. A barrier of $L = 1\ \mathrm{nm}$ gives $\kappa L \approx 11$, so $e^{-2\kappa L} \approx 10^{-10}$, and with the prefactor $16(E/V_0)(1 - E/V_0) \approx 3$ the transmission sits near $10^{-9}$, small but measurable. The mass scaling that hides tunnelling from a lion leaves it unavoidable for an electron.

---

Flashcards for this section are as follows:

- the chain that gives $\kappa \approx 3 \times 10^{37}\ \mathrm{m^{-1}}$ inside a lion's barrier ::@:: $V_0 = mgH$ at $H = 5$ m and $E = mgh$ at $h = 3$ m give $V_0 - E = mg(H - h) = 500\ \mathrm{kg} \times 9.8\ \mathrm{m/s^2} \times 2\ \mathrm{m} \approx 10^4\ \mathrm{J}$. Then $\kappa = \sqrt{2m(V_0 - E)}/\hbar \approx \sqrt{2 \times 500 \times 10^4}/(1.055 \times 10^{-34}) \approx 3 \times 10^{37}\ \mathrm{m^{-1}}$.
- the chain that gives $T \sim 10^{-9}$ for an electron on a one-nanometre barrier ::@:: $V_0 - E = 4\ \mathrm{eV} \approx 6.4 \times 10^{-19}\ \mathrm{J}$, $\kappa \approx \sqrt{2 \times 10^{-30} \times 6.4 \times 10^{-19}}/(1.055 \times 10^{-34}) \approx 1.1 \times 10^{10}\ \mathrm{m^{-1}}$, $L = 1\ \mathrm{nm}$ gives $\kappa L \approx 11$ and $e^{-2\kappa L} \approx 10^{-10}$, and the prefactor $16(E/V_0)(1 - E/V_0) \approx 3$ lifts the transmission to near $10^{-9}$.
- why a lion cannot tunnel, given $\kappa \propto \sqrt{m}$ and $T \propto e^{-2\kappa L}$ ::@:: $\kappa$ grows as $\sqrt{m}$, so for a 500 kg mass and a half-metre barrier the exponent $2\kappa L$ is of order $10^{38}$ and $e^{-2\kappa L}$ is effectively zero.
- why an electron with $m \approx 10^{-30}$ kg crosses a nanometre barrier readily ::@:: With $m \approx 10^{-30}$ kg and $L \approx 1$ nm, the exponent $\kappa L$ falls far below the lion's, so $T$ remains appreciable.

### alpha decay

A heavy nucleus holds an alpha particle in a square well and walls it in with a Coulomb barrier. Inside the nuclear radius $r_N$ the strong force dominates the Coulomb repulsion; outside, the Coulomb energy climbs as $1/r$ to a peak several times the alpha particle's few MeV of kinetic energy, so classically no path leads out. Quantum mechanically its wave function decays through the barrier and emerges on the far side.

Many nuclei heavier than lead emit alpha particles at rates spanning a factor of $10^{13}$ while their emitted energies cluster between 4 and 8 MeV. The escape probability $T \propto e^{-2\kappa L}$ turns small nucleus-to-nucleus differences in barrier height and width into differences of orders of magnitude in rate.

A 4.2 MeV alpha in uranium-238 faces a Coulomb energy of 38 MeV at $r_N = 7$ fm, and its own energy matches the Coulomb potential at 63 fm, so it must cross about 56 fm of barrier. A square top at the full 38 MeV height gives $T \approx 4 \times 10^{-121}$; halving both the height and the width to follow the true curved barrier more closely gives $T \approx 1.5 \times 10^{-41}$. The alpha crosses the nucleus in about $10^{-21}$ s, so it strikes the barrier $10^{21}$ times a second, and at $T \approx 10^{-41}$ it escapes after roughly $10^{20}$ s. The measured half-life of uranium-238 is $4.5 \times 10^9$ years, about $10^{17}$ s, so a crude square barrier lands within a few orders of magnitude of it.

---

Flashcards for this section are as follows:

- what traps an alpha particle of energy $E_\alpha \approx 5$ MeV inside a heavy nucleus classically ::@:: Outside $r_N$ the repulsive Coulomb energy rises to several times $E_\alpha$ while the strong force holds it in, so the alpha never has the energy to climb over.
- why alpha emission rates span $10^{13}$ while the emitted energies span only 4–8 MeV ::@:: The escape rate follows $T \propto e^{-2\kappa L}$, so small nucleus-to-nucleus differences in barrier height and width move the rate by orders of magnitude.
- the barrier a 4.2 MeV alpha in uranium-238 must cross, with nuclear radius $r_N = 7$ fm ::@:: The Coulomb energy at $r_N = 7$ fm is 38 MeV and the alpha's energy matches it at 63 fm, so the barrier runs from 7 fm to 63 fm, about 56 fm wide under a 38 MeV peak.
- how a transmission probability near $10^{-41}$ gives a billion-year half-life ::@:: The alpha crosses the nucleus in $10^{-21}$ s, making $10^{21}$ attempts a second, so it escapes in about $10^{20}$ s against the measured $4.5 \times 10^9$ year (about $10^{17}$ s) half-life of uranium-238.

### tunnel diode

A tunnel diode is a semiconductor junction only about 10 nm wide, in which a bias voltage adjusts the junction barrier and lets electrons tunnel through it in either direction. An ordinary junction depends on electrons and holes diffusing across it, a slow process; a tunnel diode's carriers cross by tunnelling, and the bias itself can be varied rapidly, so the device switches far faster than diffusion allows. Leo Esaki discovered the effect in 1957, and the device went into switching circuits and high-frequency oscillators; it now serves mainly in space electronics, where its long life and resistance to radiation matter.

---

Flashcards for this section are as follows:

- why a tunnel diode switches faster than an ordinary semiconductor junction ::@:: Its carriers cross the roughly 10 nm barrier by tunnelling, while an ordinary junction depends on the slower diffusion of electrons and holes across it.

### Zener breakdown

A pn junction doped heavily enough has a depletion layer only nanometres wide. Under a strong reverse bias the field tilts the bands so steeply that filled valence states on the p side line up with empty conduction states on the n side at the same energy. An electron then crosses the forbidden gap by tunnelling through it rather than being excited over it. That is Zener breakdown, and it is why a heavily doped junction breaks down at a lower reverse voltage than a lightly doped one, whose wider depletion layer fails by avalanche multiplication, a cascade of impact ionisation rather than a tunnelling process.

---

Flashcards for this section are as follows:

- how an electron crosses the band gap in Zener breakdown of a reverse-biased pn junction ::@:: By tunnelling across a depletion layer only nanometres wide, from a filled valence state on the p side to an empty conduction state at the same energy on the n side.
- why a heavily doped pn junction breaks down at a lower reverse voltage than a lightly doped one ::@:: Doping narrows the depletion layer, so the electron has less to tunnel through and Zener breakdown comes first; the wider layer of a lightly doped junction fails by avalanche multiplication instead.
