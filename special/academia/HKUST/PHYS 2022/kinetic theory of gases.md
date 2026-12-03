---
aliases:
  - kinetic theory
  - kinetic theory of gases
tags:
  - flashcard/active/special/academia/HKUST/PHYS_2022/kinetic_theory_of_gases
  - language/in/English
---

# kinetic theory of gases

The _kinetic theory of gases_ models a gas as many molecules in constant random motion, each small compared with the distances between them. Collisions with one another and with the container walls explain its pressure, volume, and temperature, and the number of degrees of freedom a molecule has fixes its heat capacity.

The model assumes four things. Molecules are point masses of negligible volume compared with the container; collisions with each other and with the walls are perfectly elastic, so no kinetic energy is lost on average; no intermolecular force acts except during a collision. The fourth is that average kinetic energy is proportional to absolute temperature.

---

Flashcards for this section are as follows:

- overview: the model and what it explains ::@:: A gas is many molecules in constant random motion, and their collisions explain the macroscopic properties of pressure, volume, and temperature.
- overview: what the number of degrees of freedom determines ::@:: The heat capacity of the gas.
- the four kinetic theory assumptions ::@:: Molecules are point masses with negligible volume; collisions are perfectly elastic; there are no intermolecular forces except during collisions; and average kinetic energy is proportional to absolute temperature.

## ideal gas law

The experimental work of Robert Boyle (1627–1691), Jacques Charles (1746–1823), and Joseph Louis Gay-Lussac (1778–1850) culminates in the ideal gas equation for $N$ molecules of a "simple" gas, $PV = Nk_BT = nN_Ak_BT = nRT$. Here $k_B = 1.38 \times 10^{-23}\ \text{J/K}$ is the Boltzmann constant, $N_A = 6.022 \times 10^{23}\ \text{mol}^{-1}$ is Avogadro's number, $n$ is the amount of gas in moles, and $R = 8.31\ \text{J mol}^{-1}\text{K}^{-1}$ is the ideal gas constant.

Molecular collisions with the walls make the pressure. Take a wall of area $A$ perpendicular to the $x$ axis. Pressure is the momentum delivered per unit area per unit time, $P = \frac{1}{A}\frac{dp}{dt}$. Split the molecules by their velocity component $v_x$. In equilibrium the distribution is symmetric, so half head toward the wall. Those with $v_x$ in $[v_x, v_x + dv_x]$ hit it within $dt$ only if they sit in the slab of thickness $v_x\,dt$ in front of it, which holds $\tfrac{1}{2} n f(v_x)\,dv_x \cdot A \cdot v_x\,dt$ of them, with $n = N/V$ the number density and $f(v_x)$ the normalised distribution of the component, $\int f(v_x)\,dv_x = 1$. For any function $g$ of $v_x$, write $\langle g \rangle = \int g(v_x) f(v_x)\,dv_x$ over the full distribution. Each collision reverses $v_x$ and delivers $\Delta p = 2mv_x$, so the wall gains $dp = \int 2mv_x \cdot \tfrac{1}{2} n f(v_x) v_x A\,dt\,dv_x = nmA\langle v_x^2\rangle\,dt$ within $dt$. Dividing by $A\,dt$ gives $P = nm\langle v_x^2\rangle$.

Equipartition gives each quadratic degree of freedom $\tfrac{1}{2}k_BT$ in equilibrium, so $\tfrac{1}{2}m\langle v_x^2\rangle = \tfrac{1}{2}k_BT$ and $\langle v_x^2\rangle = k_BT/m$. The gas is isotropic, so $\langle v^2\rangle = 3\langle v_x^2\rangle = \frac{3k_BT}{m}$ and $P = \frac{N}{V}k_BT$, which rearranges to $PV = Nk_BT$.

Four named gas laws are special cases of this equation, each holding one variable constant. Boyle's law gives $P_1V_1 = P_2V_2$ at constant $T$ and $n$: a smaller volume raises the wall collision frequency, and so the pressure. Charles's law gives $V_1/T_1 = V_2/T_2$ at constant $P$ and $n$: heating raises the average molecular speed, so the container must expand to hold the pressure. Gay-Lussac's law gives $P_1/T_1 = P_2/T_2$ at constant $V$ and $n$: heating raises the molecular speed and the force of wall collisions, and so the pressure. Avogadro's law gives $V_1/n_1 = V_2/n_2$ at constant $P$ and $T$: more molecules need a larger container to hold the pressure.

---

Flashcards for this section are as follows:

- the ideal gas equation in terms of the number of molecules $N$ and the Boltzmann constant $k_B$ ::@:: $PV = Nk_BT$.
- the ideal gas equation in terms of the amount $n$ and the ideal gas constant $R$ ::@:: $PV = nRT$, reached through $N = nN_A$.
- the value of the Boltzmann constant $k_B$ ::@:: $1.38 \times 10^{-23}\ \text{J/K}$.
- the value of Avogadro's number $N_A$ ::@:: $6.022 \times 10^{23}\ \text{mol}^{-1}$.
- the value of the ideal gas constant $R$ ::@:: $8.31\ \text{J mol}^{-1}\text{K}^{-1}$.
- the people whose work the ideal gas equation culminates ::@:: Robert Boyle, Jacques Charles, and Joseph Louis Gay-Lussac.
- Boyle's law: the relationship when $T$ and $n$ are constant ::@:: $P_1V_1 = P_2V_2$: decreasing volume increases pressure.
- Charles's law: the relationship when $P$ and $n$ are constant ::@:: $V_1/T_1 = V_2/T_2$: heating increases volume.
- Gay-Lussac's law: the relationship when $V$ and $n$ are constant ::@:: $P_1/T_1 = P_2/T_2$: heating increases pressure.
- Avogadro's law: the relationship when $P$ and $T$ are constant ::@:: $V_1/n_1 = V_2/n_2$: adding molecules increases volume.
- the kinetic-theory definition of the pressure $P$ on a wall of area $A$ ::@:: $P = \frac{1}{A}\frac{dp}{dt}$, the momentum delivered to the wall per unit area per unit time.
- with each collision reversing $v_x$ and delivering $\Delta p = 2mv_x$: the momentum the wall gains within time $dt$, and the pressure it gives ::@:: $dp = \int 2mv_x \cdot \tfrac{1}{2} n f(v_x) v_x A\,dt\,dv_x = nmA\langle v_x^2\rangle\,dt$, so dividing by $A\,dt$ gives $P = nm\langle v_x^2\rangle$.
- the pressure $P = \frac{1}{A}\frac{dp}{dt}$ on a wall of area $A$: how the molecules that hit it within time $dt$ are counted ::@:: Molecules with velocity component in $[v_x, v_x + dv_x]$ toward the wall hit only if they sit within thickness $v_x\,dt$ of it, so the count is $\tfrac{1}{2} n f(v_x)\,dv_x \cdot A \cdot v_x\,dt$, half the molecules heading toward the wall by symmetry.
- equipartition applied to one translational degree of freedom: what it gives for $\langle v_x^2\rangle$ ::@:: $\tfrac{1}{2}m\langle v_x^2\rangle = \tfrac{1}{2}k_BT$, so $\langle v_x^2\rangle = k_BT/m$, each quadratic degree of freedom carrying $\tfrac{1}{2}k_BT$ in equilibrium.
- the isotropy of an equilibrium gas: what it gives for the mean square speed $\langle v^2\rangle$ ::@:: $\langle v^2\rangle = 3\langle v_x^2\rangle$, so $\langle v^2\rangle = 3k_BT/m$.
- substituting $\langle v_x^2\rangle = k_BT/m$ into $P = nm\langle v_x^2\rangle$: the ideal gas law it yields ::@:: $P = \frac{N}{V}k_BT$, which rearranges to $PV = Nk_BT$.

## equipartition of energy

The internal energy $U$ is $N\bar K = nN_A\bar K$, with $\bar K$ the average molecular kinetic energy. Equipartition shares it equally among the $f$ degrees of freedom, giving $\bar K = \frac{f}{2}k_BT$ and $U = \frac{f}{2}nRT$.

---

Flashcards for this section are as follows:

- the average molecular kinetic energy and the absolute temperature: how the two are related ::@:: The average molecular kinetic energy is proportional to the absolute temperature.
- the internal energy $U$ in terms of the average molecular kinetic energy $\bar K$ and the number of molecules $N$ ::@:: $U = N\bar K = nN_A\bar K$.
- equipartition: the average kinetic energy per molecule in terms of $f$, $k_B$, and $T$ ::@:: $\bar K = \frac{f}{2}k_BT$; the internal energy is distributed equally among the $f$ degrees of freedom.
- equipartition: the internal energy $U$ in terms of $f$, $n$, $R$, and $T$ ::@:: $U = \frac{f}{2}nRT$.

## molar heat capacity

The heat capacity of a body is $C = Q/\Delta T = \Delta U/\Delta T$, and its molar heat capacity at constant volume is $C_V = C/n$. A gas held at constant volume does no work, so the heat added equals the change in internal energy, $Q = \Delta U$. Combining this with the equipartition result gives $C_V = \frac{dU}{n\,dT} = \frac{fR}{2}$, so measuring $C_V$ is a way to measure $f$. At constant pressure the heat capacity is larger by one gas constant, $C_p = C_V + R$.

---

Flashcards for this section are as follows:

- heat capacity $C$ in terms of the heat $Q$ and the temperature change $\Delta T$ ::@:: $C = Q/\Delta T = \Delta U/\Delta T$.
- the molar heat capacity at constant volume $C_V$ in terms of $C$ and the amount $n$ ::@:: $C_V = C/n$.
- the molar heat capacity at constant volume $C_V$ in terms of $f$ and the gas constant $R$ ::@:: $C_V = \frac{dU}{n\,dT} = \frac{fR}{2}$.
- how the number of degrees of freedom $f$ is measured ::@:: From the measured molar heat capacity, through $C_V = \frac{fR}{2}$.
- the relation between $C_p$ and $C_V$ with the gas constant $R$ ::@:: $C_p = C_V + R$.

### gases

Real gases at ordinary temperatures are close to the classical value of $C_V$ when their molecules are simple, and the polyatomic gases measure above it, with a classical $f = 6$.

| gas | molecules | $f$ (classical) | $C_V$ in $\text{J mol}^{-1}\text{K}^{-1}$ |
| --- | --- | --- | --- |
| helium | monatomic | 3 | 12.5 |
| argon | monatomic | 3 | 12.6 |
| nitrogen | diatomic | 5 | 20.7 |
| oxygen | diatomic | 5 | 20.8 |
| ammonia | polyatomic | 6 | 29.1 |
| carbon dioxide | polyatomic | 6 | 29.7 |

---

Flashcards for this section are as follows:

- helium and argon: the $f$ they correspond to and their measured $C_V$ ::@:: $f = 3$, the monatomic value, with $C_V = 12.5$ for helium and $12.6$ for argon.
- nitrogen and oxygen: the $f$ they correspond to and their measured $C_V$ ::@:: $f = 5$, the diatomic value, with $C_V = 20.7$ for nitrogen and $20.8$ for oxygen.
- the polyatomic gases of the table: their classical $f$ and their measured $C_V$ ::@:: $f = 6$, with $C_V = 29.1$ for ammonia and $29.7\ \text{J mol}^{-1}\text{K}^{-1}$ for carbon dioxide.

### large molecules

A large molecule has far more degrees of freedom, and its molar heat capacity scales with them. An alpha helix of a protein carries about $800\ \text{cal mol}^{-1}\text{K}^{-1}$, or $400R$, so $f = 800$. The protein chymotrypsinogen is larger still, at about $9000\ \text{cal mol}^{-1}\text{K}^{-1}$, or $4500R$, giving $f = 9000$.

---

Flashcards for this section are as follows:

- the alpha helix: its molar heat capacity in $\text{cal mol}^{-1}\text{K}^{-1}$ and in $R$, and the $f$ it gives ::@:: About $800\ \text{cal mol}^{-1}\text{K}^{-1} = 400R$, giving $f = 800$.
- chymotrypsinogen: its molar heat capacity in $\text{cal mol}^{-1}\text{K}^{-1}$ and in $R$, and the $f$ it gives ::@:: About $9000\ \text{cal mol}^{-1}\text{K}^{-1} = 4500R$, giving $f = 9000$.

## limits of the classical model

The classical result $C_V = \frac{fR}{2}$ holds at every temperature, but measurement does not. Each degree of freedom contributes its share of $\frac{R}{2}$ only above the temperature at which it is excited, and classical physics gives no reason for that temperature.

---

Flashcards for this section are as follows:

- the classical prediction for $C_V$ against temperature, and what measurement shows instead ::@:: The classical $C_V = \frac{fR}{2}$ is constant in temperature, while measurement shows it rising in steps as further degrees of freedom become active.

### constant-volume plateaus

Plotted against temperature, the ratio $c_V/R$ sits at a plateau of $3/2$ while only the three translational degrees of freedom are active, rises to $5/2$ once rotation becomes active, and reaches $7/2$ once vibration does.

---

Flashcards for this section are as follows:

- the three plateaus of $c_V/R$ as the temperature rises, and what is active at each ::@:: $3/2$ with only translation active, $5/2$ once rotation is active, and $7/2$ once vibration is active.

### constant-pressure levels

The same failure shows in the constant-pressure heat capacity $C_p = C_V + R$, measured in $\text{kJ kmol}^{-1}\text{K}^{-1}$ from $300\ \text{K}$ to about $3500\ \text{K}$. The noble gases argon, helium, neon, krypton, xenon, and radon hold a flat line at $f = 3$ across the whole range, air climbs towards $f = 5$, hydrogen towards $f = 6$, and carbon dioxide towards $f = 13$, still rising at $3000\ \text{K}$. Water vapour and oxygen rise between them.

---

Flashcards for this section are as follows:

- at constant pressure, the level of $f$ each of the named gases approaches over $300\ \text{K}$ to $3500\ \text{K}$ ::@:: $f = 3$ for argon, helium, neon, krypton, xenon, and radon; $f = 5$ for air; $f = 6$ for hydrogen; and $f = 13$ for carbon dioxide.

### solids

A solid fails the same way. Each atom has three directions of vibration, each with a kinetic and a potential term, so equipartition gives $3k_B$ per atom and $c_V = 3R = 24.9$ J mol⁻¹ K⁻¹. That number holds at room temperature and collapses towards zero below it, as $T^3$, which no classical count allows. The reason is the one that empties a gas's vibrational levels: a vibration accepts energy only in quanta, so it stops storing heat once $kT$ falls below the quantum. [specific heat of solids](specific%20heat%20of%20solids.md) develops the two models that reproduce the measured curve.

---

Flashcards for this section are as follows:

- the equipartition prediction $c_V$ for a solid, and how it fails ::@:: $c_V = 3R = 24.9$ J mol⁻¹ K⁻¹ from three directions of vibration, which holds near room temperature and falls towards zero as $T^3$ below it.
- why the same freeze-out that empties a gas's vibrational mode empties a solid's heat capacity once $kT < \hbar\omega$ ::@:: A vibration takes energy only in quanta $\hbar\omega$, so once $kT$ falls below the quantum the mode stops storing heat.

## Maxwell–Boltzmann distribution

Maxwell derived the distribution of molecular speeds in the 1850s, and Boltzmann made the calculation more rigorous by 1895, so the result is called the Maxwell–Boltzmann distribution. For $N$ molecules of mass $m$ at temperature $T$, the number with speeds near $v$ is $f(v) = 4\pi N\left(\frac{m}{2\pi k_B T}\right)^{3/2} v^2 e^{-mv^2/(2k_B T)}$, with $k_B$ the Boltzmann constant. Its peak is the most probable speed at that temperature. Nitrogen at $300$, $1000$, and $4000\ \text{K}$ shows what raising the temperature does: the peak moves to higher speed while the curve spreads and flattens. Measurement was not precise enough in 1895 to check the shape, and experiment confirmed it in 1921.

![the Maxwell–Boltzmann speed distribution drawn as three curves at 100 K, 1200 K and 3000 K, the peak moving to higher speed and the curve spreading and flattening as the temperature rises, with the most probable, mean and root-mean-square speeds marked on each](attachments/Maxwell-Boltzmann-Distribution-simple-axis-labels.svg)

The derivation sits on the density of the velocity triple $(v_x, v_y, v_z)$, whose Boltzmann factor separates as $e^{-m(v_x^2+v_y^2+v_z^2)/(2k_BT)}$. Normalising over all velocities gives $p(v_x, v_y, v_z) = \left(\frac{m}{2\pi k_BT}\right)^{3/2} e^{-m(v_x^2+v_y^2+v_z^2)/(2k_BT)}$, the product of three identical one-dimensional normal densities, one per component. The density is therefore a multivariate normal in three dimensions, with zero mean and covariance matrix $(k_BT/m) I$. The same variance in every direction makes it spherically symmetric, so it depends on the velocity only through $v^2 = v_x^2+v_y^2+v_z^2$, and each component is an independent normal random variable.

The speed distribution is the radial part of that multivariate normal. In spherical coordinates a shell of radius $v$ and thickness $dv$ has volume $4\pi v^2\,dv$, so its share of the probability is $4\pi v^2 p(v_x,v_y,v_z)\,dv$, the density evaluated at $v^2 = v_x^2+v_y^2+v_z^2$. Multiplying by the $N$ molecules gives the $f(v)$ of the first paragraph, whose factor $v^2$ comes from the geometry of the shell, not from the Gaussian itself. Equivalently, $v/\sqrt{k_BT/m}$ follows the chi distribution with three degrees of freedom: the magnitude $\sqrt{z_1^2+z_2^2+z_3^2}$ of three independent standard normal variables $z_1$, $z_2$, $z_3$.

Unlike the symmetric multivariate normal behind it, the speed distribution lives only on $v\geq0$ and is right-skewed, which shows in the order of its three characteristic speeds: the most probable $v_p = \sqrt{2k_BT/m}$, the mean $\bar v = \sqrt{8k_BT/(\pi m)}$, and the root-mean-square $v_{rms} = \sqrt{3k_BT/m}$.

By the central limit theorem, a gas property that sums very many independent molecular contributions is also normal, though for a different reason.

---

Flashcards for this section are as follows:

- the Maxwell–Boltzmann distribution $f(v)$ for $N$ molecules of mass $m$ at temperature $T$, with $k_B$ the Boltzmann constant ::@:: $f(v) = 4\pi N\left(\frac{m}{2\pi k_B T}\right)^{3/2} v^2 e^{-mv^2/(2k_B T)}$, the number of molecules with speeds near $v$.
- what the peak of the Maxwell–Boltzmann speed distribution of a gas gives ::@:: The most probable speed of a molecule at that temperature.
- what raising the temperature $T$ does to the Maxwell–Boltzmann speed distribution of nitrogen ::@:: The peak moves to higher speed and the curve spreads and flattens, as the $300$, $1000$, and $4000\ \text{K}$ curves show.
- what distribution the density $p(v_x, v_y, v_z)$ of the velocity triple of an equilibrium gas is ::@:: a multivariate normal distribution, the product of three identical one-dimensional normal densities, one per component.
- the mean and covariance matrix of the multivariate normal followed by the molecular velocities of a gas at temperature $T$ ::@:: mean zero and covariance matrix $(k_BT/m) I$, the number $k_BT/m$ times the identity matrix, so the density is spherically symmetric.
- why the speed distribution $f(v)$ carries the factor $v^2$ ::@:: the shell geometry: in spherical coordinates the shell at radius $v$ has volume $4\pi v^2\,dv$, so it collects $4\pi v^2 p(v_x,v_y,v_z)$ of the multivariate normal.
- what distribution $v/\sqrt{k_BT/m}$ has, in terms of independent standard normal variables $z_1$, $z_2$, $z_3$ ::@:: the chi distribution with three degrees of freedom, the distribution of $\sqrt{z_1^2+z_2^2+z_3^2}$, scaled by $\sqrt{k_BT/m}$ to give $v$.
- how the Maxwell–Boltzmann speed distribution $f(v)$ differs in shape from the multivariate normal it derives from ::@:: it lives only on $v\geq 0$, rises from zero and tails off asymmetrically, where the multivariate normal is symmetric about its zero mean.
- the order of the most probable, mean, and root-mean-square speeds $v_p$, $\bar v$, and $v_{rms}$ of a Maxwell–Boltzmann gas at temperature $T$ ::@:: $v_p = \sqrt{2k_BT/m} < \bar v = \sqrt{8k_BT/(\pi m)} < v_{rms} = \sqrt{3k_BT/m}$, the order a right-skewed distribution produces.
- which theorem makes an aggregate gas property that sums very many independent molecular contributions take a normal distribution ::@:: the central limit theorem.
- ![the Maxwell–Boltzmann speed distribution drawn as three curves at 100 K, 1200 K and 3000 K, the peak moving to higher speed and the curve spreading and flattening as the temperature rises, with the most probable, mean and root-mean-square speeds marked on each](attachments/Maxwell-Boltzmann-Distribution-simple-axis-labels.svg) ::@:: Three curves at rising temperature: the peak moves to higher speed, the curve spreads and flattens, and the most probable, mean and root-mean-square speeds sit in that order on each, marked 1, 2 and 3.
- draw the Maxwell–Boltzmann speed distribution at three temperatures, marking the three characteristic speeds ::@:: Three right-skewed curves, the hottest with its peak furthest right and its curve lowest and widest, each carrying the most probable, mean and root-mean-square speeds in increasing order. <p> ![the Maxwell–Boltzmann speed distribution drawn as three curves at 100 K, 1200 K and 3000 K, the peak moving to higher speed and the curve spreading and flattening as the temperature rises, with the most probable, mean and root-mean-square speeds marked on each](attachments/Maxwell-Boltzmann-Distribution-simple-axis-labels.svg)

## effusion and diffusion

Effusion is the escape of gas molecules through a tiny hole into a vacuum, and diffusion is the intermixing of different gases driven by concentration gradients. Graham's law states that a gas's effusion rate is inversely proportional to the square root of its molar mass: $\text{Rate}_1/\text{Rate}_2 = \sqrt{m_2/m_1}$. At the same temperature, lighter molecules have the higher root-mean-square speed $v_{\text{rms}} = \sqrt{3k_BT/m}$, so they effuse and diffuse faster. Hydrogen, the lightest gas, effuses roughly four times faster than oxygen.

---

Flashcards for this section are as follows:

- effusion: what it is ::@:: The escape of gas molecules through a tiny hole into a vacuum.
- diffusion: what it is ::@:: The intermixing of different gases driven by concentration gradients.
- Graham's law: the relationship between effusion rate and molar mass ::@:: $\text{Rate}_1/\text{Rate}_2 = \sqrt{m_2/m_1}$: the rate is inversely proportional to the square root of the molar mass. <!-- check: ignore-line[two_sided_calc_warning]: conceptual -->
- root-mean-square speed: its formula ::@:: $v_{\text{rms}} = \sqrt{3k_BT/m}$. <!-- check: ignore-line[two_sided_calc_warning]: conceptual -->
