---
aliases:
  - LJ potential
  - Lennard-Jones 12-6 potential
  - Lennard-Jones potential
tags:
  - flashcard/active/special/academia/HKUST/PHYS_2022/Lennard-Jones_potential
  - language/in/English
---

# Lennard-Jones potential

The Lennard-Jones potential is the standard model of the energy between two neutral atoms. It has a steep repulsive core at short range and a slow attractive tail at long range. It is written either with the coefficients $C_6$ and $C_{12}$ or with the scales $\sigma$ and $\varepsilon$.

---

Flashcards for this section are as follows:

- the shape of the Lennard-Jones potential between two neutral atoms ::@:: A steep repulsive core at short range and a slow attractive tail at long range.
- the two ways the Lennard-Jones potential is written, in $C_6$ and $C_{12}$ or in $\sigma$ and $\varepsilon$ ::@:: Two forms of one curve, converting into each other: $C_6$ and $C_{12}$ as coefficients, $\sigma$ and $\varepsilon$ as scales.

## dispersion and exclusion terms

$V(r) = -C_6/r^6 + C_{12}/r^{12}$: the $r^{-6}$ term attracts and the $r^{-12}$ term repels. The attraction is the dispersion interaction. Each atom's electron cloud fluctuates into an instantaneous dipole, and the two dipoles pull on each other. The repulsion is the exclusion principle resisting the overlap of the two electron clouds.

---

Flashcards for this section are as follows:

- the Lennard-Jones potential between two neutral atoms a distance $r$ apart ::@:: $V(r) = -C_6/r^6 + C_{12}/r^{12}$: an $r^{-6}$ attraction under an $r^{-12}$ repulsion.
- the origin of the $r^{-6}$ attraction in the Lennard-Jones potential ::@:: The dispersion interaction: fluctuating electron clouds form instantaneous dipoles that pull on each other.
- the origin of the $r^{-12}$ repulsion in the Lennard-Jones potential ::@:: The exclusion principle resisting the overlap of the two electron clouds.

## reduced form

In the scales $\sigma$ and $\varepsilon$ the same potential reads $V(r) = 4\varepsilon\left[(\sigma/r)^{12} - (\sigma/r)^6\right]$. There $\sigma$ is the separation where $V$ crosses zero and $\varepsilon$ is the well depth. The two writings match term by term: $C_6 = 4\varepsilon\sigma^6$ and $C_{12} = 4\varepsilon\sigma^{12}$, so $\sigma = (C_{12}/C_6)^{1/6}$ and $\varepsilon = C_6^2/(4C_{12})$.

![the Lennard-Jones potential against separation, falling steeply from a repulsive wall to cross zero at σ, bottoming one ε deep at r_m, and flattening towards zero as the separation grows](attachments/Graph%20of%20Lennard-Jones%20potential.png)

---

Flashcards for this section are as follows:

- the Lennard-Jones potential $V(r)$ in the scales $\sigma$ and $\varepsilon$ ::@:: $V(r) = 4\varepsilon\left[(\sigma/r)^{12} - (\sigma/r)^6\right]$.
- what $\sigma$ and $\varepsilon$ mark on the Lennard-Jones curve ::@:: $\sigma$ is the separation where $V$ crosses zero; $\varepsilon$ is the well depth, $V = -\varepsilon$ at the bottom.
- the conversions between $C_6$, $C_{12}$, $\sigma$, and $\varepsilon$ ::@:: $C_6 = 4\varepsilon\sigma^6$ and $C_{12} = 4\varepsilon\sigma^{12}$, so $\sigma = (C_{12}/C_6)^{1/6}$ and $\varepsilon = C_6^2/(4C_{12})$.
- ![the Lennard-Jones potential against separation, falling steeply from a repulsive wall to cross zero at σ, bottoming one ε deep at r_m, and flattening towards zero as the separation grows](attachments/Graph%20of%20Lennard-Jones%20potential.png) ::@:: The Lennard-Jones curve: a steep repulsive wall inside $\sigma$, a zero crossing at $\sigma$, a well bottoming at $-\varepsilon$ at $r_{\min} = 2^{1/6}\sigma$, and a tail flattening towards zero beyond. <!-- check: ignore-line[two_sided_calc_warning]: conceptual -->
- draw the Lennard-Jones potential, marking where it crosses zero and where it bottoms out ::@:: Steep repulsion inside $\sigma$, zero at $\sigma$, a well one $\varepsilon$ deep at $r_{\min} \approx 1.12\,\sigma$, and a slow rise to zero beyond. <p> ![the Lennard-Jones potential against separation, falling steeply from a repulsive wall to cross zero at σ, bottoming one ε deep at r_m, and flattening towards zero as the separation grows](attachments/Graph%20of%20Lennard-Jones%20potential.png) <!-- check: ignore-line[two_sided_calc_warning]: conceptual -->

## equilibrium and small oscillation

The potential bottoms out at $r_{\min} = 2^{1/6}\sigma \approx 1.12\,\sigma$, where $V(r_{\min}) = -\varepsilon$, so a pair held there feels no force. A pair displaced slightly swings about it. Near $r_{\min}$ the well is harmonic, with stiffness $V''(r_{\min}) = 36 \cdot 2^{2/3}\varepsilon/\sigma^2$, so the pair oscillates at $\omega = \sqrt{V''(r_{\min})/\mu}$, with $\mu = m_1 m_2/(m_1 + m_2)$ the reduced mass. At equal $\sigma$ and $\varepsilon$ only the masses differ, and the heavier pair swings more slowly.

---

Flashcards for this section are as follows:

- the separation $r_{\min}$ at which the Lennard-Jones potential bottoms out, and the value of $V$ there ::@:: $r_{\min} = 2^{1/6}\sigma \approx 1.12\,\sigma$, with $V(r_{\min}) = -\varepsilon$.
- the angular frequency of a pair's small oscillation about $r_{\min}$ ::@:: $\omega = \sqrt{V''(r_{\min})/\mu}$, with the stiffness $V''(r_{\min}) = 36 \cdot 2^{2/3}\varepsilon/\sigma^2$ and $\mu$ the reduced mass.
- the reduced mass of two atoms of masses $m_1$ and $m_2$ ::@:: $\mu = m_1 m_2/(m_1 + m_2)$.
- which of two atom pairs with equal $\sigma$ and $\varepsilon$ but different masses oscillates more slowly ::@:: The heavier pair, since the reduced mass sits under the square root in $\omega = \sqrt{V''/\mu}$.

## neutral atom pairs

The dispersion attraction that binds liquid argon is the one an ideal gas neglects, and the repulsive wall is what stops a condensed phase from collapsing. This is not a chemical bond. No charges are exchanged, and the well depth measures in thousandths to hundredths of an electronvolt, against the electronvolts that hold a bond together.

---

Flashcards for this section are as follows:

- which atoms the Lennard-Jones potential describes, and what kind of interaction it is ::@:: Pairs of neutral atoms, rare gases first among them: a dispersion attraction and an overlap repulsion, with no charges exchanged.
- how the Lennard-Jones well depth compares with the energy of a chemical bond ::@:: Thousandths to hundredths of an electronvolt, far below the electronvolts that hold a bond together.
- which part of the Lennard-Jones potential an ideal gas neglects ::@:: The dispersion attraction between the atoms' fluctuating electron clouds, the one that binds liquid argon.

## binding energy

The uncertainty principle forbids the ground state from sitting at $r_{\min}$, so a bound pair holds zero-point energy even at $T = 0$. The binding energy is the depth $\varepsilon$ less that zero-point energy: the energy needed to carry the atoms from the bottom of the well to zero at $r = \infty$.

---

Flashcards for this section are as follows:

- the binding energy of a Lennard-Jones pair, in terms of its well depth $\varepsilon$ ::@:: The depth $\varepsilon$ less the zero-point energy, since the ground state sits above the bottom of the well.
- why the binding energy of a Lennard-Jones pair is less than its well depth $\varepsilon$ ::@:: The uncertainty principle keeps the ground state off the minimum at $r_{\min}$, so the pair already holds zero-point energy when it is bound.
