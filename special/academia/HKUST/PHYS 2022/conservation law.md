---
aliases:
  - conservation law
  - conservation laws
tags:
  - flashcard/active/special/academia/HKUST/PHYS_2022/conservation_law
  - language/in/English
---

# conservation law

A _conservation law_ states that some measurable property of an isolated physical system does not change as the system evolves. Classical physics rests on four: energy in all its forms, electric charge, linear momentum, and angular momentum. Energy and charge are conserved in all interactions; momentum holds in the absence of external forces, and angular momentum in the absence of external torque. Relativity makes mass part of the conservation of energy, a pair sometimes called conservation of mass-energy, though energy is the term still used. Elementary particles add baryon number and lepton number.

---

Flashcards for this section are as follows:

- definition of a conservation law ::@:: A measurable property of an isolated physical system does not change as the system evolves.
- the four conserved quantities of classical physics and the condition each needs ::@:: Energy and electric charge, in all interactions; linear momentum, without external forces; angular momentum, without external torque.
- the quantity relativity adds to the conservation of energy, and the name the pair takes ::@:: Mass, the pair sometimes called mass-energy.
- the conserved quantities that appear at the level of elementary particles ::@:: Baryon number and lepton number.

## invariances behind the laws

Each conservation law comes with an invariance: a way the laws of physics stay the same. Energy is conserved because the laws are the same at every time (time invariance), linear momentum because they are the same at every place (space invariance), and angular momentum because they are the same in every direction (rotation invariance). Charge is conserved because of gauge invariance. Other quantities are invariant in some interactions and not others: time reversal, parity, and distance among them. Newtonian, or Galilean, invariance holds between [inertial frames](inertial%20frame.md) but fails in relativity, where a new invariance principle replaces it.

---

Flashcards for this section are as follows:

- energy conservation: the invariance behind it ::@:: Time invariance.
- linear momentum conservation: the invariance behind it ::@:: Space invariance.
- angular momentum conservation: the invariance behind it ::@:: Rotation invariance.
- charge conservation: the invariance behind it ::@:: Gauge invariance.
- parameters that are invariant in some interactions and not others ::@:: Time reversal, parity, and distance.
- the invariance of Newtonian mechanics that relativity has to give up ::@:: Newtonian, or Galilean, invariance.

## additive quantum numbers

### baryon number

Baryon number $B$ is $+1$ for a baryon, $-1$ for an antibaryon, and $0$ for everything else, and the total is the same before and after every reaction yet observed. In low-energy nuclear physics the law is the older statement that nucleon number is conserved; it also covers the hyperons, which all carry $B = +1$.

Producing one antiproton needs $B = 1 + 1 = 2$ on both sides, so $p + p \to p + p + p + \bar p$ is the cheapest such reaction and three protons must emerge. Nothing forbids proton decay outright: it would violate baryon number, and with no lighter baryon to decay into it would need a new particle, which is why searches for it double as tests of that conservation.

---

Flashcards for this section are as follows:

- the value of baryon number $B$ for a baryon, an antibaryon, and any other particle ::@:: $+1$, $-1$, and $0$.
- the cheapest reaction that produces one antiproton, $B = 2$ on each side, and why no fewer than three protons emerge ::@:: $p + p \to p + p + p + \bar p$.
- why proton decay would violate a conservation law, and what it would also require ::@:: Baryon number; with no lighter baryon to decay into, it would need a new particle.

### lepton number

Lepton number is counted per family: $L_e = +1$ for the electron and the electron neutrino, $-1$ for their antiparticles, and $0$ for everything else, with $L_\mu$ and $L_\tau$ defined the same way on the muon and tau families. Conserving each family separately decides which neutrino a decay must emit: in $n \to p + e^- + \bar\nu_e$ the right side needs $L_e = (+1) + (-1) = 0$, which only the antineutrino supplies, while a neutrino would give $L_e = 2$.

The three family laws hold in most reactions but not all: neutrino oscillation changes a neutrino's family in flight, so only the total $L = L_e + L_\mu + L_\tau$ survives exactly.

---

Flashcards for this section are as follows:

- the values of $L_e$ for the electron, the electron neutrino, the positron, and the electron antineutrino ::@:: $+1$ for the electron and the electron neutrino, $-1$ for the positron and the electron antineutrino.
- how many lepton conservation laws there are for $L_e$, $L_\mu$, and $L_\tau$ ::@:: Three, one per family, each counted separately.
- why $n \to p + e^- + \bar\nu_e$ must emit an antineutrino rather than a neutrino, in terms of $L_e$ ::@:: The electron gives $L_e = +1$, so the antineutrino's $L_e = -1$ brings the total back to $0$; a neutrino would give $2$.
- which of the lepton laws neutrino oscillation breaks, and whether the total $L = L_e + L_\mu + L_\tau$ survives ::@:: Each family's law is broken; the total survives.

### strangeness

Strangeness $S$ labels the strange particles: the kaons carry $+1$, the $\Lambda$ and the $\Sigma$ family $-1$, the $\Xi$ family $-2$, and the $\Omega^-$ $-3$, with the antiparticles taking the opposite sign. It is conserved in the strong and electromagnetic interactions and violated in the weak one, by no more than one unit at a time.

Strange particles are produced in pairs, because the strong interaction cannot change $S$ and so must create $+1$ with $-1$. The $K^0$, the lightest $S = +1$ particle, has nothing strange to decay into, so it waits for the weak interaction, which is why it lives $10^{-8}\ \text{s}$ rather than the $10^{-16}\ \text{s}$ of the $\pi^0$.

Hypercharge $Y = S + B$ is conserved wherever strangeness is, so the two laws are not independent.

---

Flashcards for this section are as follows:

- the strangeness $S$ of the kaons, the $\Lambda$, the $\Xi$ family, and $\Omega^-$ ::@:: $+1$, $-1$, $-2$, and $-3$.
- the largest change in strangeness, $|\Delta S|$, a single weak decay can make ::@:: One unit.
- why strange particles of strangeness $S$ are produced in pairs ::@:: The strong interaction conserves strangeness, so a particle of $S = +1$ must be made with one of $S = -1$.
- why $K^0$ lives $10^{-8}\ \text{s}$ where $\pi^0$ lives $10^{-16}\ \text{s}$ ::@:: $K^0$ is the lightest $S = +1$ particle and has no strange state to decay into, so it waits for the weak interaction; $\pi^0$ decays electromagnetically.
- the definition of hypercharge $Y$, and where it is conserved ::@:: $Y = S + B$, conserved in the strong and electromagnetic interactions but not the weak one.

## discrete symmetries

Three operators act on a state without changing it continuously: charge conjugation $C$ swaps every particle for its antiparticle, parity $P$ inverts the spatial coordinates, and time reversal $T$ runs the clock backwards. Each names a symmetry that may or may not hold; a test asks whether a process and its image occur at the same rate.

---

Flashcards for this section are as follows:

- the three discrete symmetry operators $C$, $P$ and $T$ and what each does ::@:: Charge conjugation $C$ swaps particles with antiparticles, parity $P$ inverts the spatial coordinates, and time reversal $T$ reverses the direction of time.

### parity

Parity inversion sends $x, y, z \to -x, -y, -z$. Under it a momentum reverses and an angular momentum does not, so a state and its mirror image differ in the correlation between spin and momentum. Electromagnetic and strong phenomena are unchanged by the inversion, and parity was assumed to hold in the weak interaction too until 1956, when it turned out that no experiment had tested it there.

Two cosmic-ray particles, the $\theta$ and the $\tau$, of mass about $493\ \text{MeV}/c^2$ and lifetime about $11\ \text{ns}$ decayed as $\theta^+ \to \pi^+ + \pi^0$ and $\tau^+ \to \pi^+ + \pi^- + \pi^+$. With the pion's parity $-1$, the two final states carry $(-1)^2 = +1$ and $(-1)^3 = -1$, so if parity is conserved in the decay the initial particles cannot be the same one. Either two particles share a mass and a lifetime to a suspicious precision, or one particle decays both ways and parity is not conserved in the weak interaction.

---

Flashcards for this section are as follows:

- what parity inversion does to a momentum and to an angular momentum ::@:: It reverses the momentum and leaves the angular momentum unchanged.
- the mass and the lifetime shared by the $\theta$ and the $\tau$, in $\text{MeV}/c^2$ and $\text{ns}$ ::@:: About $493\ \text{MeV}/c^2$ and about $11\ \text{ns}$.
- the two decays of the $\theta^+$ and the $\tau^+$, and the final-state parity each carries ::@:: $\theta^+ \to \pi^+ + \pi^0$ with $(-1)^2 = +1$, and $\tau^+ \to \pi^+ + \pi^- + \pi^+$ with $(-1)^3 = -1$.
- the conclusion the $\theta$ and $\tau$ puzzle forces, given the parities $+1$ and $-1$ ::@:: Either they are two particles of coincident mass and lifetime, or they are one particle and parity is violated in the weak interaction.

### parity violation experiment

The test is a beta decay counted along and against a fixed nuclear spin. For a transition probability $W(\vec p, \vec S)$, parity conservation requires $W(\vec p, \vec S) = W(-\vec p, \vec S)$, because the inversion flips the electron momentum and leaves the spin.

The experiment used $^{60}\text{Co}$, which beta-decays to $^{60}\text{Ni}$, with nuclear spins aligned by a magnetic field of about $1\ \text{T}$ at a temperature near $0.01\ \text{K}$, since a thermal field competes with the aligning one. A detector sat above the sample, on the spin axis, and counted the electrons; reversing the field flipped the spin alignment and left the geometry alone, so the two counts differ only through the spin direction. More electrons left opposite the spin than along it, so parity is not conserved in the weak interaction, and the $\theta$ and the $\tau$ are one particle, the kaon.

---

Flashcards for this section are as follows:

- the condition parity conservation imposes on a beta-decay probability $W(\vec p, \vec S)$, and what the symbols mean ::@:: $W(\vec p, \vec S) = W(-\vec p, \vec S)$, with $\vec p$ the electron momentum and $\vec S$ the nuclear spin; the inversion flips $\vec p$ and not $\vec S$.
- the nuclide $^{60}\text{Co}$, the field $B$, and the temperature of the parity experiment ::@:: $^{60}\text{Co}$ decaying to $^{60}\text{Ni}$, in a field of about $1\ \text{T}$ at about $0.01\ \text{K}$.
- why the magnetic field is reversed instead of the detector being moved ::@:: Reversing the field reverses the spin alignment while leaving the geometry fixed, so the two counts differ only through the spin direction.
- the result of the $^{60}\text{Co}$ count, and what it establishes about the weak interaction ::@:: More electrons leave opposite the spin than along it, so parity is violated in the weak interaction and the $\theta$ and the $\tau$ are one particle.

### charge conjugation and CP

Charge conjugation reverses charge and magnetic moment. It holds for the strong and electromagnetic interactions and fails for the weak one.

CP applies both at once, and for years after parity fell it was believed exact. The neutral kaon tests it because the weak interaction splits $K^0$ into two states of definite CP: the short-lived $K_S$, with $\text{CP} = +1$, decaying to two pions of total $\text{CP} = +1$, and the long-lived $K_L$, with $\text{CP} = -1$, decaying to three pions of total $\text{CP} = -1$. CP appears conserved, and the two lifetimes, $8.9 \times 10^{-11}\ \text{s}$ and $5.1 \times 10^{-8}\ \text{s}$, differ by three orders of magnitude.

A beam of neutral kaons left to travel ends up almost purely $K_L$, so only $K_L$ decays should remain. In 1964 a beam of that kind was seen to decay to two pions in about $0.3\%$ of its decays. CP is not conserved either; since CPT is believed exact, time reversal must be violated in compensation, and that violation was later measured directly as a $0.66 \pm 0.18\%$ excess in the rate of one neutral-kaon transition over its reverse.

---

Flashcards for this section are as follows:

- what charge conjugation does, and where it holds ::@:: It reverses charge and magnetic moment, swapping particles with antiparticles; it holds for the strong and electromagnetic interactions and fails for the weak one.
- the CP of $K_S$ and $K_L$, and the pions each decays into ::@:: $K_S$ has $\text{CP} = +1$ and decays to two pions; $K_L$ has $\text{CP} = -1$ and decays to three.
- the lifetimes of $K_S$ and $K_L$, in seconds ::@:: $8.9 \times 10^{-11}\ \text{s}$ and $5.1 \times 10^{-8}\ \text{s}$.
- the 1964 observation that broke CP, stated as a fraction of $K_L$ decays ::@:: About $0.3\%$ of $K_L$ decays went to two pions, a $\text{CP} = +1$ final state from a $\text{CP} = -1$ state.
- why $CP$ violation forces $T$ violation, given that $CPT$ is exact ::@:: CPT is believed exact, so a failure of CP must be compensated by a failure of $T$.
- the measured size $A$ of the direct time-reversal violation in the neutral kaon system ::@:: A $0.66 \pm 0.18\%$ excess rate for one transition over its reverse.

## status of the laws

The conservation laws cannot be proven. Physicists accept them as correct and build explanations on them, and while an explanation works they do not ask why the laws hold.

---

Flashcards for this section are as follows:

- the proof status of the conservation laws, and what physicists do instead ::@:: They cannot be proven; physicists accept them as correct and build explanations on them.
