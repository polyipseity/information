---
aliases:
  - infinite potential well
  - infinite square well
  - infinite square-well potential
  - particle in a box
tags:
  - flashcard/active/special/academia/HKUST/PHYS_2022/particle_in_a_box
  - language/in/English
---

# particle in a box

The particle in a box, or infinite square well, is the simplest system with quantised energy. A particle of mass $m$ is confined to $0 < x < L$ by impenetrable walls, so $V(x) = 0$ inside and $V = \infty$ outside. A standing-wave count and the Schrödinger equation give the same levels, $E_n = n^2h^2/(8mL^2)$ for $n = 1, 2, 3, \ldots$, and both leave the ground state above zero.

---

Flashcards for this section are as follows:

- what the particle-in-a-box model confines, and its energy levels $E_n$ ::@:: A particle of mass $m$ confined to $0 < x < L$ by impenetrable walls, with $V = 0$ inside and $V = \infty$ outside; its energies are quantised as $E_n = n^2h^2/(8mL^2)$.
- the ground-state energy $E_1$ of the box ::@:: $E_1 = h^2/(8mL^2)$, nonzero: the particle cannot be at rest.

## one-dimensional box

### standing-wave quantisation

A wave confined between two fixed walls survives only at the wavelengths that fit, $n(\lambda/2) = L$, so $\lambda_n = 2L/n$. A travelling electron of that wavelength carries momentum $p = h/\lambda_n$ and kinetic energy $E_n = p^2/2m = n^2h^2/(8mL^2)$. Wave optics alone lands on the same levels the Schrödinger equation produces later: the de Broglie relation $\lambda = h/p$ turns a count of half-wavelengths into a quantisation condition. The uncertainty principle reaches a floor by a shorter route: confining the particle to $L$ forces $p \gtrsim \hbar/(2L)$, so $K \gtrsim \hbar^2/(2mL^2)$, a factor $\pi^2$ below the standing-wave $E_1 = \pi^2\hbar^2/(2mL^2)$. Both leave the ground state above zero, and the wave count is the sharper of the two.

---

Flashcards for this section are as follows:

- the standing-wave condition between $\lambda$ and $L$ inside the box ::@:: $n(\lambda/2) = L$, hence $\lambda_n = 2L/n$ for $n = 1, 2, 3, \ldots$.
- the momentum a standing wavelength $\lambda_n = 2L/n$ carries in the box ::@:: The de Broglie relation gives $p = h/\lambda_n$, so $p_n = nh/(2L)$.
- how the energy levels $E_n$ follow from the momenta $p_n$ ::@:: $E_n = p_n^2/2m$ with $p_n = nh/(2L)$ gives $E_n = n^2h^2/(8mL^2)$.
- how the uncertainty floor $\hbar^2/(2mL^2)$ for a box of width $L$ compares with the standing-wave ground level $E_1$ ::@:: $E_1 = \pi^2\hbar^2/(2mL^2)$ sits $\pi^2$ above the floor; both keep the ground state above zero.

### Schrödinger derivation

Inside the well the time-independent Schrödinger equation is $-\frac{\hbar^2}{2m}\frac{d^2\psi}{dx^2} = E\psi$. Solutions of $\psi'' = -k^2\psi$ are the complex exponentials $\psi = Ae^{ikx} + Be^{-ikx}$, and Euler's formula $e^{\pm ikx} = \cos kx \pm i\sin kx$ makes the real pair $\sin kx$, $\cos kx$ an equally general basis. A real symmetric well keeps $\psi$ real in the trigonometric basis and exposes the parity of the states. The general solution is $\psi = A\sin kx + B\cos kx$ with $k = \sqrt{2mE}/\hbar$, and both walls force it to vanish. The wall at $x = 0$ kills the cosine, leaving $B = 0$; the wall at $x = L$ forces $\sin kL = 0$, so $kL = n\pi$ with $n = 1, 2, 3, \ldots$, and the zero and negative roots give the trivial zero wave function. Substituting $k_n = n\pi/L$ back into $E = \hbar^2k^2/2m$ reproduces $E_n = n^2\pi^2\hbar^2/(2mL^2) = n^2h^2/(8mL^2)$, and normalisation over the well, $\int_0^L \sin^2(n\pi x/L)\,dx = L/2$, gives $\psi_n(x) = \sqrt{2/L}\,\sin(n\pi x/L)$. The time-dependent states follow by multiplying by the phase factor $e^{-iE_n t/\hbar}$. Forcing $\psi$ to zero across zero width makes $\psi'$ jump at each wall, the mathematical trace of an infinitely repulsive force, so $V = \infty$ idealises a very steep finite wall rather than a physical potential.

---

Flashcards for this section are as follows:

- what the boundary condition $\psi(0) = 0$ does to $\psi = A\sin kx + B\cos kx$ ::@:: $\psi(0) = 0$ sets $B = 0$, killing the cosine part.
- what the boundary condition $\psi(L) = 0$ forces on $k$ ::@:: $\psi(L) = 0$ forces $\sin kL = 0$, so $k_n = n\pi/L$ with $n \geq 1$.
- the normalised ground-state wave function $\psi_1(x)$ ::@:: $\psi_1(x) = \sqrt{2/L}\,\sin(\pi x/L)$, with energy $E_1 = \pi^2\hbar^2/(2mL^2) = h^2/(8mL^2)$.
- why $n = 0$ is excluded ::@:: It gives $\psi = 0$ everywhere and no particle; $n$ and $-n$ give the same physical state up to a sign.
- the value of the normalisation integral $\int_0^L \sin^2(n\pi x/L)\,dx$ for the box eigenfunctions ::@:: $\int_0^L \sin^2(n\pi x/L)\,dx = L/2$ for every integer $n \geq 1$.
- the normalised box eigenfunction that the integral $\int_0^L \sin^2(n\pi x/L)\,dx = L/2$ produces ::@:: $\psi_n(x) = \sqrt{2/L}\,\sin(n\pi x/L)$ on $0 < x < L$.
- what forcing $\psi$ to zero across the zero width of an infinite wall does to $\psi'$ ::@:: $\psi'$ jumps at each wall, a derivative discontinuity at the boundary.
- what the jump in $\psi'$ at an infinite wall implies physically ::@:: The discontinuity is the trace of an infinitely repulsive force; $V = \infty$ idealises a very steep finite wall rather than a physical potential.
- Euler's formula connecting $e^{\pm ikx}$ to the trigonometric functions ::@:: $e^{\pm ikx} = \cos kx \pm i\sin kx$.
- what Euler's formula $e^{\pm ikx} = \cos kx \pm i\sin kx$ implies for the solutions of $\psi'' = -k^2\psi$ ::@:: The complex exponentials $\psi = Ae^{ikx} + Be^{-ikx}$ and the real pair $\psi = A\sin kx + B\cos kx$ span the same solution space.
- why the box is solved with $\sin kx$ and $\cos kx$ rather than $e^{\pm ikx}$ ::@:: For a real symmetric well the trigonometric basis keeps $\psi$ real and exposes the parity of the states.

### probability and nodes

The probability density $|\psi_n(x)|^2 = (2/L)\sin^2(n\pi x/L)$ oscillates $n$ times across the box and has $n-1$ interior nodes where the particle is never found. The ground state peaks at the centre. Symmetry about the midpoint gives $\langle x \rangle = L/2$ at every level. The states are real and stationary, so $\langle p \rangle = 0$: the particle is as likely to run left as right. The momentum spread $\langle p^2 \rangle = 2mE_n$ stays nonzero. Higher levels pile their probability toward the walls, and for large $n$ the oscillating density averages to the uniform $1/L$ that a classical particle produces. The first three levels are drawn below, wave function then density. <p> ![three axes side by side, each showing psi for one level of a box: n = 1 is a single hump above the dashed zero line, n = 2 has one node at the centre of the box, n = 3 has two nodes splitting it into three lobes, and every curve starts and ends on the line at the two walls](attachments/box_state_wave_functions.svg) ![three axes side by side, each showing the square of psi for one level of a box: n = 1 is one hump centred in the box, n = 2 is two equal humps, n = 3 is three equal humps, and every set touches the dashed zero line at the walls and at the interior nodes](attachments/box_state_probability_densities.svg)

---

Flashcards for this section are as follows:

- the node count of the $n$-th level ::@:: $n-1$ interior nodes, where $|\psi_n|^2 = 0$.
- the mean position $\langle x \rangle$ and mean momentum $\langle p \rangle$ in any level ::@:: $\langle x \rangle = L/2$ by symmetry; $\langle p \rangle = 0$ because the state is real and stationary, while $\langle p^2 \rangle = 2mE_n \neq 0$.
- how the quantum density $|\psi_n|^2$ approaches the classical one ::@:: As $n$ grows, the oscillations of $|\psi_n|^2$ average to the uniform density $1/L$, the correspondence limit.
- the level $n = 3$ of a box of width $L$: which function is drawn for it, and how many interior nodes does it have? :@: The wave function $\psi_3(x) = \sqrt{2/L}\,\sin(3\pi x/L)$, with two interior nodes at $x = L/3$ and $x = 2L/3$ splitting it into three lobes. <p> ![three axes side by side, each showing psi for one level of a box: n = 1 is a single hump above the dashed zero line, n = 2 has one node at the centre of the box, n = 3 has two nodes splitting it into three lobes, and every curve starts and ends on the line at the two walls](attachments/box_state_wave_functions.svg)

## correspondence with the vibrating string

A string fixed at both ends supports the same series: allowed wavelengths $\lambda_n = 2L/n$, frequencies $f_n = nv/2L$, and $n-1$ nodes per mode. The box replaces the string's wave speed with the electron's de Broglie velocity and frequency with energy through $E = hf$, but the mode count is identical.

---

Flashcards for this section are as follows:

- the shared structure: which $\lambda_n$ do the box and the fixed string allow? ::@:: Both allow $\lambda_n = 2L/n$ with $n-1$ interior nodes; the box adds $E_n = n^2h^2/(8mL^2)$ through $E = p^2/2m$.
- how the box's energy ladder compares with the string's frequency ladder $f_n = nv/2L$ ::@:: String frequencies are equally spaced; box energies grow as $n^2$, so the level gaps widen with $n$, though both count modes through $\lambda_n = 2L/n$.

## higher dimensions

### three-dimensional box

Confining the particle to a rectangular box of sides $L_x, L_y, L_z$ adds two hard walls and two quantum numbers. The potential is separable, so the wave function factorises as $\psi(x,y,z) = \psi_x(x)\psi_y(y)\psi_z(z)$ and the energy splits into three one-dimensional pieces, $E = E_x + E_y + E_z$ with $E_i = n_i^2\pi^2\hbar^2/(2mL_i^2)$. For a cubic box of side $L$ this gives $E = \frac{\pi^2\hbar^2}{2mL^2}(n_x^2 + n_y^2 + n_z^2)$ with $\psi = A\sin\frac{n_x\pi x}{L}\sin\frac{n_y\pi y}{L}\sin\frac{n_z\pi z}{L}$. Distinct triples can share one energy: $(2,1,1)$, $(1,2,1)$ and $(1,1,2)$ all give $n_x^2+n_y^2+n_z^2 = 6$, a degeneracy the box's symmetry produces. Breaking that symmetry, by stretching one side to $2L$ for instance, splits the shared level.

---

Flashcards for this section are as follows:

- the energies of a rectangular box $L_x, L_y, L_z$ ::@:: $E = \frac{\pi^2\hbar^2}{2m}\left(\frac{n_x^2}{L_x^2} + \frac{n_y^2}{L_y^2} + \frac{n_z^2}{L_z^2}\right)$ from three separable one-dimensional factors.
- the degeneracy of the cubic box at $n_x^2+n_y^2+n_z^2 = 6$ ::@:: Three states, $(2,1,1)$, $(1,2,1)$ and $(1,1,2)$, share $E = \frac{6\pi^2\hbar^2}{2mL^2}$; any symmetry-breaking perturbation splits them.

### confinement energy scales

Because $E_n = n^2h^2/(8mL^2)$, mass and width decide where quantum structure shows up. A macroscopic body in a macroscopic box has an astronomically small $E_1$: it sits at an enormous quantum number $n$, and adjacent levels lie so close that no measurement resolves one from the next.

Shrink the box to nuclear size and the same formula lands on real nuclear energies. A proton confined to a $10^{-14}$ m box has $E_1 \approx 2$ MeV and $E_2 = 4E_1 \approx 8$ MeV, so the drop from the first excited state to the ground state releases $\Delta E \approx 6$ MeV, a sensible nuclear level spacing. An electron in the same box fares differently because $E_1 \propto 1/m$: its smaller mass lifts $E_1$ to about $10^4$ MeV, thousands of times its own 0.511 MeV rest energy, where the nonrelativistic equation no longer applies. Even a relativistic treatment leaves energies far above those of the electrons seen leaving nuclei in β decay, so electrons do not sit inside nuclei.

---

Flashcards for this section are as follows:

- what the box formula $E_n = n^2h^2/(8mL^2)$ says about mass and width ::@:: Every level falls as $m$ or $L^2$ grows, so confinement energies are largest for light particles in small boxes.
- what the box model with $E_1 = h^2/(8mL^2)$ predicts for a macroscopic object ::@:: $E_1 = h^2/(8mL^2)$ is astronomically small, the object sits at a huge $n$, and adjacent levels are too close together to resolve.
- the ground-state and first-excited energies of a proton in a $10^{-14}$ m box ::@:: $E_1 \approx 2$ MeV and $E_2 = 4E_1 \approx 8$ MeV, so the transition energy is $\Delta E \approx 6$ MeV.
- what the same $10^{-14}$ m box gives an electron ::@:: $E_1 \propto 1/m$ puts it near $10^4$ MeV, thousands of times the 0.511 MeV rest energy, where the nonrelativistic treatment fails and the estimate rules electrons out of nuclei.

### quantum dots

A semiconductor crystal a few nanometres across confines its electron and its hole in all three directions, so it is a three-dimensional box of width $L$ holding one particle pair, and the observed gap is the bulk gap plus the confinement energy. Since the spacing runs as $1/L^2$, shrinking the dot widens the gap and blues the light it emits, $\lambda = hc/E_g$, while growing it narrows the gap and reds the light. Dots of cadmium selenide or indium phosphide are made to cover the visible range from $1.8$ to $3.1$ eV. The [nanotechnology](nanotechnology.md) note takes up their applications.

---

Flashcards for this section are as follows:

- how the emission wavelength $\lambda$ of a quantum dot of width $L$ shifts as $L$ shrinks ::@:: $\lambda$ shortens, because the level spacing grows as $1/L^2$ and widens the gap $E_g$, and $\lambda = hc/E_g$.
- what sets the band gap $E_g$ of a quantum dot of width $L$ against the bulk gap of the same material ::@:: The bulk gap plus the confinement energy of the box, so $E_g$ exceeds the bulk gap and grows as $L$ shrinks.

## finite wells and barriers

Relaxing the walls of the three-dimensional box to a finite depth $V_0$ lowers every level and binds only finitely many, as the [finite potential well](finite%20potential%20well.md) sets out. A particle that tunnels through a finite barrier rather than bouncing off an infinite wall is the [quantum tunnelling](quantum%20tunnelling.md) problem.

---

Flashcards for this section are as follows:

- what relaxing the infinite walls of the box to a finite depth $V_0$ does to the levels ::@:: Every level drops below its infinite-well value and only finitely many bound states remain, the finite potential well.
- the two problems the three-dimensional box leads into ::@:: Relaxing the walls to finite depth gives the finite potential well; a finite barrier instead of an infinite wall gives quantum tunnelling.
