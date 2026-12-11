|                                                                                                                                                                                                                                                          [Linear analog <br/> electronic filters](electronic%20filter.md)                                                                                                                                                                                                                                                         |
| :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------: |
|                                                           __[Network synthesis filters](network%20synthesis%20filters.md)__- [Butterworth filter](Butterworth%20filter.md) <br/> - [Chebyshev filter](Chebyshev%20filter.md) <br/> - [Elliptic \(Cauer\) filter](elliptic%20filter.md) <br/> - [Bessel filter](Bessel%20filter.md) <br/> - [Gaussian filter](Gaussian%20filter.md) <br/> - [Optimum "L" \(Legendre\) filter](Optimum%20%5FL%5F%20filter.md) <br/> - [Linkwitz–Riley filter](Linkwitz–Riley%20filter.md)                                                           |
| __[Image impedance filters](composite%20image%20filter.md)__- [Constant k filter](constant%20k%20filter.md) <br/> - [m-derived filter](m-derived%20filter.md) <br/> - [General image filters](general%20mn-type%20image%20filter.md) <br/> - [Zobel network](Zobel%20network.md) \(constant R\) filter <br/> - [Lattice filter](lattice%20phase%20equaliser.md) \(all-pass\) <br/> - [Bridged T delay equalizer](bridged%20T%20delay%20equaliser.md) \(all-pass\) <br/> - [Composite image filter](composite%20image%20filter.md) <br/> - [mm'-type filter](mm'-type%20filter.md) |
|                                                                                                                                                                                                         __Simple filters__- [RC filter](RC%20circuit.md) <br/> - [RL filter](RL%20circuit.md) <br/> - [LC filter](LC%20circuit.md) <br/> - [RLC filter](RLC%20circuit.md)                                                                                                                                                                                                         |
|                                                                                                                                     <!-- - [v](https://en.wikipedia.org/wiki/Template:Linear%20analog%20electronic%20filter) <br/> - [t](https://en.wikipedia.org/wiki/Template%20talk:Linear%20analog%20electronic%20filter) <br/> - [e](https://en.wikipedia.org/wiki/Special:EditPage/Template%3ALinear%20analog%20electronic%20filter) -->                                                                                                                                    |

> ![Pictorial representation of an RLC circuit.](../../archives/Wikimedia%20Commons/RLC%20series.png)
>
> A series RLC network \(in order\): a resistor, an inductor, and a capacitor

<!-- markdownlint MD028 -->

> ![Output tank circuit \([LC circuit, tuned circuit](https://en.wikipedia.org/wiki/tuned_circuit)\) of [power amplifier](https://en.wikipedia.org/wiki/power_amplifier) of [shortwave](https://en.wikipedia.org/wiki/shortwave) [amateur](https://en.wikipedia.org/wiki/amateur_radio) [radiotelegraph](https://en.wikipedia.org/wiki/radiotelegraph) [transmitter](https://en.wikipedia.org/wiki/transmitter) from 1938. It consists of an [inductor](https://en.wikipedia.org/wiki/inductor) _\(coil, top\)_ connected in parallel with a variable [capacitor](https://en.wikipedia.org/wiki/capacitor) _\(bottom\)_. It serves as a [bandpass filter](https://en.wikipedia.org/wiki/bandpass_filter), removing any harmonic frequencies from the output so they will not be radiated by the antenna. Since the output power is 1 kilowatt the voltage on the circuit is several thousand volts, so to prevent arcing the capacitor plates are more widely spaced than a low voltage capacitor, and the coil is mounted on standoff insulators. The tuned circuit must have a narrow bandwidth \(high [Q](https://en.wikipedia.org/wiki/Q)\) to filter the narrow CW signal, and the coil shows high Q construction: it is made of a single layer winding with turns separated to reduce losses from [proximity effect](https://en.wikipedia.org/wiki/proximity_effect), of thick silver-plated wire to reduce losses from [skin effect](https://en.wikipedia.org/wiki/skin_effect), suspended in air without a coil form to reduce [dielectric losses](https://en.wikipedia.org/wiki/dielectric_loss).](../../archives/Wikimedia%20Commons/Tuned%20circuit%20of%20shortwave%20radio%20transmitter%20from%201938.jpg)
>
> Tuned circuit of a [shortwave](shortwave.md) [radio transmitter](radio%20transmitter.md). This circuit does not have a discrete resistor, but all circuits have some intrinsic resistance, causing them to function as an RLC circuit.

An __RLC circuit__ is an [electrical circuit](electrical%20circuit.md) consisting of a [resistor](electrical%20resistance.md) \(R\), an [inductor](inductor.md) \(L\), and a [capacitor](capacitor.md) \(C\), connected [in series or in parallel](series%20and%20parallel%20circuits.md). The name of the circuit is derived from the letters that are used to denote the constituent components of this circuit, where the sequence of the components may vary from RLC.

The circuit forms a [harmonic oscillator](harmonic%20oscillator.md) for current, and [resonates](resonance.md) in a manner similar to an [LC circuit](LC%20circuit.md). Introducing the resistor increases the decay of these oscillations, which is also known as [damping](damping.md). The resistor also reduces the peak resonant frequency. Some resistance is unavoidable even if a resistor is not specifically included as a component.

RLC circuits have many applications as [oscillator circuits](electronic%20oscillator.md). [Radio receivers](receiver%20(radio).md) and [television sets](television%20set.md) use them for [tuning](tuner%20(electronics).md) to select a narrow frequency range from ambient radio waves. In this role, the circuit is often referred to as a tuned circuit. An RLC circuit can be used as a [band-pass filter](band-pass%20filter.md), [band-stop filter](band-stop%20filter.md), [low-pass filter](low-pass%20filter.md) or [high-pass filter](high-pass%20filter.md). The tuning application, for instance, is an example of band-pass filtering. The RLC filter is described as a _second-order_ circuit, meaning that any voltage or current in the circuit can be described by a second-order [differential equation](differential%20equation.md) in [circuit analysis](network%20analysis%20(electrical%20circuits).md).

The three circuit elements, R, L and C, can be combined in a number of different [topologies](topology%20(electronics).md). All three elements in series or all three elements in parallel are the simplest in concept and the most straightforward to analyse. There are, however, other arrangements, some with practical importance in real circuits. One issue often encountered is the need to take into account inductor resistance. Inductors are typically constructed from coils of wire, the resistance of which is not usually desirable, but it often has a significant effect on the circuit.

## basic concepts

### resonance

An important property of this circuit is its ability to resonate at a specific frequency, the [resonance frequency](electrical%20resonance.md), _f_<sub>0</sub>. Frequencies are measured in units of [hertz](hertz.md). In this article, [angular frequency](angular%20frequency.md), _ω_<sub>0</sub>, is used because it is more mathematically convenient. This is measured in [radians](radian.md) per second. They are related to each other by a simple proportion,

$$\omega_0 = 2 \pi f_0 \,.$$

[Resonance](resonance.md) occurs because energy for this situation is stored in two different ways: in an [electric field](electric%20field.md) as the capacitor is charged and in a magnetic field as current flows through the inductor. Energy can be transferred from one to the other within the circuit and this can be oscillatory. A mechanical analogy is a weight suspended on a spring which will oscillate up and down when released. This is no passing metaphor; a weight on a spring is described by exactly the same second order differential equation as an RLC circuit and for all the properties of the one system there will be found an analogous property of the other. The mechanical property answering to the resistor in the circuit is friction in the spring–weight system. Friction will slowly bring any oscillation to a halt if there is no external force driving it. Likewise, the resistance in an RLC circuit will "damp" the oscillation, diminishing it with time if there is no driving AC power source in the circuit.

The resonant frequency is defined as the frequency at which the [impedance](electrical%20impedance.md) of the circuit is at a minimum. Equivalently, it can be defined as the frequency at which the impedance is purely real \(that is, purely resistive\). This occurs because the impedances of the inductor and capacitor at resonant frequency are equal but of opposite sign and cancel out. Circuits where L and C are in parallel rather than series actually have a maximum impedance rather than a minimum impedance. For this reason they are often described as [antiresonators](antiresonance.md); it is still usual, however, to name the frequency at which this occurs as the resonant frequency.

### natural frequency

The resonance frequency is defined in terms of the impedance presented to a driving source. It is still possible for the circuit to carry on oscillating \(for a time\) after the driving source has been removed or it is subjected to a step in voltage \(including a step down to zero\). This is similar to the way that a [tuning fork](tuning%20fork.md) will carry on ringing after it has been struck, and the effect is often called ringing. This effect is the peak natural resonance frequency of the circuit and in general is not exactly the same as the driven resonance frequency, although the two will usually be quite close to each other. Various terms are used by different authors to distinguish the two, but resonance frequency unqualified usually means the driven resonance frequency. The driven frequency may be called the [undamped](undamped.md) resonance frequency or undamped natural frequency and the peak frequency may be called the damped resonance frequency or the damped natural frequency. The reason for this terminology is that the driven resonance frequency in a series or parallel resonant circuit has the value.<sup>[\[1\]](#^ref-1)</sup>

$$\omega_0 = \frac{1}{\sqrt{L\,C~} } \,~.$$

This is exactly the same as the resonance frequency of a lossless LC circuit – that is, one with no resistor present. The resonant frequency for a _driven_ RLC circuit is the same as a circuit in which there is no damping, hence undamped resonant frequency. The resonant frequency peak amplitude, on the other hand, does depend on the value of the resistor and is described as the damped resonant frequency. A _highly damped_ circuit will fail to resonate at all, when not driven. A circuit with a value of resistor that causes it to be just on the edge of ringing is called [critically damped](critically%20damped.md). Either side of critically damped are described as [underdamped](underdamped.md) \(ringing happens\) and [overdamped](overdamped.md) \(ringing is suppressed\).

Circuits with topologies more complex than straightforward series or parallel \(some examples described later in the article\) have a driven resonance frequency that deviates from $\ \omega_0 = 1/\sqrt{L\,C~}\ $, and for those the undamped resonance frequency, damped resonance frequency and driven resonance frequency can all be different.

### damping

[Damping](damping.md) is caused by the resistance in the circuit. It determines whether or not the circuit will resonate naturally \(that is, without a driving source\). Circuits that will resonate in this way are described as underdamped and those that will not are overdamped. Damping attenuation \(symbol _α_\) is measured in [nepers](neper.md) per second. However, the unitless [damping factor](damping.md) \(symbol _ζ_, zeta\) is often a more useful measure, which is related to _α_ by

$$\ \zeta = \frac {\alpha}{\ \omega_0\ }\ .$$

The special case of _ζ_ = 1 is called _critical damping_ and represents the case of a circuit that is just on the border of oscillation. It is the minimum damping that can be applied without causing oscillation.

### bandwidth

The resonance effect can be used for filtering, the rapid change in impedance near resonance can be used to pass or block signals close to the resonance frequency. Both band-pass and band-stop filters can be constructed and some filter circuits are shown later in the article. A key parameter in [filter design](filter%20design.md) is [bandwidth](bandwidth%20(signal%20processing).md). The bandwidth is measured between the [cutoff frequencies](cutoff%20frequency.md), most frequently defined as the frequencies at which the power passed through the circuit has fallen to half the value passed at resonance. There are two of these half-power frequencies, one above, and one below the resonance frequency

$$\Delta \omega = \omega_2 - \omega_1 \,,$$

where Δ<!-- markdown separator -->_ω_ is the bandwidth, _ω_<sub>1</sub> is the lower half-power frequency and _ω_<sub>2</sub> is the upper half-power frequency. The bandwidth is related to attenuation by

$$\Delta \omega = 2 \alpha \,,$$

where the units are radians per second and [nepers](neper.md) per second respectively.<sup>\[_[citation needed](https://en.wikipedia.org/wiki/Wikipedia:Citation%20needed)_\]</sup> Other units may require a conversion factor. A more general measure of bandwidth is the fractional bandwidth, which expresses the bandwidth as a fraction of the resonance frequency and is given by

$$B_\mathrm{f} = \frac {\Delta \omega}{\omega_0} \,.$$

The fractional bandwidth is also often stated as a percentage. The damping of filter circuits is adjusted to result in the required bandwidth. A narrow band filter, such as a [notch filter](notch%20filter.md), requires low damping. A wide band filter requires high damping.

### _Q_ factor

The [_Q_ factor](Q%20factor.md) is a widespread measure used to characterise resonators. It is defined as the peak energy stored in the circuit divided by the average energy dissipated in it per radian at resonance. Low-_Q_ circuits are therefore damped and lossy and high-_Q_ circuits are underdamped and prone to amplitude extremes if driven at the resonant frequency.<sup>[\[a\]](#^ref-a)</sup> _Q_ is related to bandwidth; low-_Q_ circuits are wide-band and high-_Q_ circuits are narrow-band. In fact, it happens that _Q_ is the inverse of fractional bandwidth <p> &nbsp;&nbsp;&nbsp;&nbsp; $Q = \frac{1}{\, B_\mathrm{f} \,} = \frac {\omega_\text{o} }{\, \operatorname{\Delta} \omega \,} \;$.<sup>[\[2\]](#^ref-2)</sup> <p> _Q_ factor is directly proportional to [selectivity](selectivity%20(radio).md), as the _Q_ factor depends inversely on bandwidth.

For a series resonant circuit \([as shown below](#series%20circuit)\), the _Q_ factor can be calculated as follows:<sup>[\[2\]](#^ref-2)</sup> <p> &nbsp;&nbsp;&nbsp;&nbsp; $Q = \frac {X}{\, R \;} = \frac {1}{\, \omega_\text{o} R\, C \,} = \frac {\, \omega_\text{o} L \,}{R} = \frac{1}{\, R \;} \sqrt{\frac{L}{\, C \,}\,} = \frac{\, Z_\text{o} \,}{R\;} \;$,<sup>[\[2\]](#^ref-2)</sup> <p> where $\, X \,$ is the reactance _either_ of $\, L \,$ or of $\, C \,$ at resonance, and $\, Z_\text{o} \equiv \sqrt{\frac{L}{\, C \,}\,} \;$.

### scaled parameters

The parameters _ζ_, _B_<sub>f</sub>, and _Q_ are all scaled to _ω_<sub>0</sub>. This means that circuits which have similar parameters share similar characteristics regardless of whether or not they are operating in the same frequency band.

The article next gives the analysis for the series RLC circuit in detail. Other configurations are not described in such detail, but the key differences from the series case are given. The general form of the differential equations given in the series circuit section are applicable to all second order circuits and can be used to describe the voltage or current in any [element](electrical%20element.md) of each circuit.

## series circuit

> ![RLC series circuit](../../archives/Wikimedia%20Commons/RLC%20series%20circuit%20v1.svg)
>
> __Figure 1:__ RLC series circuit
>
> - _V_, the voltage source powering the circuit
> - _I_, the current admitted through the circuit
> - _R_, the effective resistance of the combined load, source, and components
> - _L_, the inductance of the [inductor](inductor.md) component
> - _C_, the capacitance of the [capacitor](capacitor.md) component

In this circuit, the three components are all in series with the [voltage source](voltage%20source.md). The governing [differential equation](differential%20equation.md) can be found by substituting into [Kirchhoff's voltage law](Kirchhoff's%20voltage%20law.md#Kirchhoff's%20voltage%20law) \(KVL\) the [constitutive equation](constitutive%20equation.md) for each of the three elements. From KVL,

$$V_\mathrm{R}(t) + V_\mathrm{L}(t) + V_\mathrm{C}(t) = V(t)\,,$$

where _V<sub>R</sub>_, _V_<sub>L</sub> and _V_<sub>C</sub> are the voltages across _R_, _L_, and _C_, respectively, and _V_\(_t_\) is the voltage from the source. All are a function of time _t_, since they may be time-varying.

Substituting $V_R(t) = R\ I(t) \,$, $\, V_\mathrm{L}(t) = L\frac{ \mathrm{d}I(t) }{ \mathrm{d}t } \,$ and $\, V_\mathrm{C}(t) = V_\mathrm{C}(0) + \frac{1}{\,C\,} \int_{0}^t I(\tau) \, \mathrm{d}\tau \,$ into the equation above yields:

$$RI(t) + L \frac{\, \mathrm{d} I(t) \,}{ \mathrm{d}t } + V_\mathrm{C}(0) + \frac{1}{\, C \,} \int_{0}^t I(\tau)\, \mathrm{d} \tau = V(t) \;.$$

For the case where the source is an unchanging voltage, taking the [time derivative](time%20derivative.md) and dividing by _L_ \(and reordering the first two terms and eliminating the 0 from taking the derivative of the constant 3rd term\) leads to the following second order differential equation:

$$\frac{\mathrm{d}^2}{\mathrm{d} t^2} I(t) + \frac{R}{\, L \,} \frac{\mathrm{d} }{\mathrm{d}t} I(t) + \frac{1}{\,L\,C\,} I(t) = 0\;.$$

This can usefully be expressed in a more generally applicable form:

$$\frac{\mathrm{d}^2}{\mathrm{d}t^2} I(t) + 2 \alpha \frac{\mathrm{d} }{\mathrm{d}t} I(t) + \omega_0^2 I(t) = 0 \;.$$

_α_ and _ω_<sub>0</sub> are both in units of [angular frequency](angular%20frequency.md). _α_ is called the _neper frequency_, or _attenuation_, and is a measure of how fast the [transient response](transient%20response.md) of the circuit will die away after the stimulus has been removed. Neper occurs in the name because the units can also be considered to be [nepers](neper.md) per second, neper being a [logarithmic unit](logarithmic%20unit.md#logarithmic%20units) of attenuation. _ω_<sub>0</sub> is the angular resonance frequency.<sup>[\[3\]](#^ref-3)</sup>

For the case of the series RLC circuit these two parameters are given by:<sup>[\[4\]](#^ref-4)</sup>

$$\begin{aligned} \alpha &= \frac{R}{\, 2L \,} \\ \omega_0 &= \frac{1}{\, \sqrt{L\,C\,} \,} \;. \end{aligned}$$

A useful parameter is the _damping factor_, _ζ_, which is defined as the ratio of these two; although, sometimes _ζ_ is not used, and _α_ is referred to as _damping factor_ instead; hence requiring careful specification of one's use of that term.<sup>[\[5\]](#^ref-5)</sup>

$$\zeta \equiv \frac{\alpha}{\, \omega_0 \,} \;.$$

In the case of the series RLC circuit, the damping factor is given by

$$\zeta = \frac{\, R \,}{2} \sqrt{ \frac{C}{\, L \,} \,} = \frac{1}{\ 2 Q\ } ~.$$

The value of the damping factor determines the type of transient that the circuit will exhibit.<sup>[\[6\]](#^ref-6)</sup>

### transient response

> ![Transient response plot of a series RLC circuit. Plotted for various values of damping factor. L and C are both normalised to one.](../../archives/Wikimedia%20Commons/RLC%20transient%20plot.svg)
>
> Plot showing underdamped and overdamped responses of a series RLC circuit to a voltage input step of 1 V. The critical damping plot is the bold red curve. The plots are normalised for _L_ = 1, _C_ = 1 and _ω_<sub>0</sub> = 1.

The differential equation has the [characteristic equation](linear%20homogeneous%20differential%20equation.md#homogeneous%20equation%20with%20constant%20coefficients),<sup>[\[7\]](#^ref-7)</sup>

$$s^2 + 2 \alpha s + \omega_0^2 = 0 \,.$$

The roots of the equation in _s_-domain are,<sup>[\[7\]](#^ref-7)</sup>

$$\begin{aligned} s_1 &= -\alpha +\sqrt{ \alpha^2 - \omega_0^2 \,} = -\omega_0 \left( \zeta -\sqrt{\zeta^2 - 1 \,} \right ) = \frac{ -\omega_0 }{\ \zeta + \sqrt{\zeta^2 - 1 \ } \ } \ ,\\ s_2 &= -\alpha -\sqrt{ \alpha^2 - \omega_0^2 \,} = -\omega_0 \left( \zeta +\sqrt{ \zeta^2 - 1 \,} \right ) \;. \end{aligned}$$

The general solution of the differential equation is an exponential in either root or a linear superposition of both,

$$I(t) = A_1 e^{s_1 t} + A_2 e^{s_2 t} \;.$$

The coefficients _A_<sub>1</sub> and _A_<sub>2</sub> are determined by the [boundary conditions](boundary%20condition.md) of the specific problem being analysed. That is, they are set by the values of the currents and voltages in the circuit at the onset of the transient and the presumed value they will settle to after infinite time.<sup>[\[8\]](#^ref-8)</sup> The differential equation for the circuit solves in three different ways depending on the value of _ζ_. These are overdamped \(_ζ_ \> 1\), underdamped \(_ζ_ \< 1\), and critically damped \(_ζ_ = 1\).

#### overdamped response

The overdamped response \(_ζ_ \> 1\) is<sup>[\[9\]](#^ref-9)</sup>

$$I(t) = A_1 e^{-\omega_0 \left( \zeta + \sqrt {\zeta^2 - 1} \right) t} + A_2 e^{-\omega_0 \left( \zeta - \sqrt {\zeta^2 - 1} \right) t } \;.$$

The overdamped response is a decay of the transient current without oscillation.<sup>[\[10\]](#^ref-10)</sup>

#### underdamped response

The underdamped response \(_ζ_ \< 1\) is<sup>[\[11\]](#^ref-11)</sup>

$$I(t) = B_1 e^{-\alpha t} \cos (\omega_\mathrm{d} t) + B_2 e^{-\alpha t} \sin (\omega_\mathrm{d} t) \,.$$

By applying standard [trigonometric identities](list%20of%20trigonometric%20identities.md#linear%20combinations) the two [trigonometric functions](trigonometric%20functions.md) may be expressed as a single sinusoid with phase shift,<sup>[\[12\]](#^ref-12)</sup>

$$I(t) = B_3 e^{-\alpha t} \sin( \omega_\mathrm{d} t + \varphi ) \;.$$

The underdamped response is a decaying oscillation at frequency _ω_<sub>d</sub>. The oscillation decays at a rate determined by the attenuation α. The exponential in α describes the [envelope](envelope%20(waves).md) of the oscillation. _B_<sub>1</sub> and _B_<sub>2</sub> \(or _B_<sub>3</sub> and the phase shift _φ_ in the second form\) are arbitrary constants determined by boundary conditions. The frequency _ω_<sub>d</sub> is given by<sup>[\[11\]](#^ref-11)</sup>

$$\omega_\mathrm{d} = \sqrt{ \omega_0^2 - \alpha^2 } = \omega_0 \sqrt{ 1 - \zeta^2 \,} \;.$$

This is called the damped resonance frequency or the damped natural frequency. It is the frequency the circuit will naturally oscillate at if not driven by an external source. The resonance frequency, _ω_<sub>0</sub>, which is the frequency at which the circuit will resonate when driven by an external oscillation, may often be referred to as the undamped resonance frequency to distinguish it.<sup>[\[13\]](#^ref-13)</sup>

#### critically damped response

The critically damped response \(_ζ_ = 1\) is<sup>[\[14\]](#^ref-14)</sup>

$$I(t) = D_1 t e^{ -\alpha t } + D_2 e^{ -\alpha t } \;.$$

The critically damped response represents the circuit response that decays in the fastest possible time without going into oscillation. This consideration is important in control systems where it is required to reach the desired state as quickly as possible without overshooting. _D_<sub>1</sub> and _D_<sub>2</sub> are arbitrary constants determined by boundary conditions.<sup>[\[15\]](#^ref-15)</sup>

### Laplace domain

The series RLC can be analyzed for both transient and steady AC state behavior using the [Laplace transform](Laplace%20transform.md).<sup>[\[16\]](#^ref-16)</sup> If the voltage source above produces a waveform with Laplace-transformed _V_\(_s_\) \(where _s_ is the [complex frequency](complex%20frequency.md) _s_ = _σ_ + _jω_\), [Kirchhoff's voltage law](Kirchhoff's%20voltage%20law.md#Kirchhoff's%20voltage%20law) \(KVL\) can be applied in the Laplace domain:

$$V(s) = I(s) \left( R + L\,s + \frac{1}{\,C\,s\,} \right) \,,$$

where _I_\(_s_\) is the Laplace-transformed current through all components. Solving for _I\(s\)_:

$$I(s) = \frac{1}{\, R + L\,s + \frac{1}{\,C\,s\,} \,} V(s) \;.$$

And rearranging, we have

$$I(s) = \frac{s}{\, L\ \left( s^2 + \frac{R}{\,L\,}s + \frac{1}{\,L\,C\,} \right) \,} V(s) \;.$$

#### Laplace admittance

Solving for the Laplace [admittance](admittance.md) _Y_\(_s_\):

$$Y(s) = \frac{ I(s) }{\, V(s) \,} = \frac{s}{\, L\ \left( s^2 + \frac{R}{\,L\,}s + \frac{1}{\,L\,C\,} \right) \,} \,.$$

Simplifying using parameters _α_ and _ω_<sub>0</sub> defined in the previous section, we have

$$Y(s) = \frac{ I(s) }{\, V(s) \,} = \frac{s}{\, L\ \left( s^2 + 2 \alpha s + \omega_0^2 \right) \,} \;.$$

#### poles and zeros

The [zeros](zero%20(complex%20analysis).md) of _Y_\(_s_\) are those values of _s_ where _Y_\(_s_\) = 0:

$$s = 0 \quad \mbox{and} \quad |s| \rightarrow \infty \;.$$

The [poles](pole%20(complex%20analysis).md) of _Y_\(_s_\) are those values of s where _Y_\(_s_\) → ∞. By the [quadratic formula](quadratic%20equation.md), we find

$$s = - \alpha \pm \sqrt{ \alpha^2 - \omega_0^2 \,} \;.$$

The poles of _Y_\(_s_\) are identical to the roots _s_<sub>1</sub> and _s_<sub>2</sub> of the [characteristic polynomial](characteristic%20polynomial.md) of the differential equation in the section above.

#### general solution

For an arbitrary _V_\(_t_\), the solution obtained by inverse transform of _I_\(_s_\) is:

- In the underdamped case, _ω_<sub>0</sub> \> _α_: <p> $$I(t) = \frac{1}{\,L\,}\ \int_0^t V(t - \tau) e^{-\alpha\tau} \left[ \cos( \omega_\mathrm{d} \tau ) - \frac{\alpha}{\ \omega_\mathrm{d}\ } \sin( \omega_\mathrm{d}\tau ) \right] \, d\tau\,,$$
- In the critically damped case, _ω_<sub>0</sub> = _α_: <p> $$\ I(t) = \frac{1}{\ L\ }\ \int_0^t V(t - \tau) e^{-\alpha\tau}\ \left[\ 1 - \alpha \tau\ \right]\ \mathrm{d}\tau\ ,$$
- In the overdamped case, _ω_<sub>0</sub> \< _α_: <p> $$\ I(t) = \frac{1}{\ L\ }\ \int_0^t V(t - \tau) e^{-\alpha\tau} \left[ \cosh( \omega_\mathrm{r}\tau ) - \frac{\alpha}{\ \omega_\mathrm{r}\ } \sinh( \omega_\mathrm{r}\tau ) \right] \, d\tau\ ,$$

where ${\omega}_{r} = \sqrt{ {\alpha}^{2} − {\omega}_{0}^{2} }$, and cosh and sinh are the usual [hyperbolic functions](hyperbolic%20function.md).

#### sinusoidal steady state

> ![Bode magnitude plot for the voltage across different elements of an RLC series circuit. Natural frequency = 1 rad/s, damping ratio = 0.4](../../archives/Wikimedia%20Commons/RLC%20Series%20Circuit%20Bode%20Magnitude%20Plot.svg)
>
> Bode magnitude plot for the voltages across the elements of an RLC series circuit. Natural frequency _ω_<sub>0</sub> = 1 rad/s, damping ratio _ζ_ = 0.4.

Sinusoidal steady state is represented by letting _s_ = _jω_, where _j_ is the [imaginary unit](imaginary%20unit.md). Taking the magnitude of the above equation with this substitution:

$$\big| Y(j \omega) \big| = \frac{1}{\sqrt{ R^2 + \left( \omega L - \frac{1}{\, \omega C \,} \right)^2 } \,} \;.$$

and the current as a function of _ω_ can be found from

$$\big| I( j \omega ) \big| = \big| Y(j \omega) \big| \cdot \bigl| V(j \omega) \bigr| \;.$$

There is a peak value of \|_I_\(_jω_\)\|. The value of _ω_ at this peak is, in this particular case, equal to the undamped natural resonance frequency.<sup>[\[17\]](#^ref-17)</sup> This means that the maximum voltage across the resistor, and thus maximum heat dissipation, occurs at the natural frequency.

$$\omega_0 = \frac{1}{\, \sqrt{L\ C\ } \,} \;.$$

From the [frequency response](frequency%20response.md) of the current, the frequency response of the voltages across the various circuit elements can also be determined \(see figure\). Moreover, the maximum voltage across the capacitor happens at a frequency

$$\omega_C = \frac{\ \sqrt{ \tfrac{L}{\ C\ } - \tfrac{1}{2} R^2}\ }{ L } = \omega_0 \sqrt{ 1 - 2\zeta^2 } \;,$$

whereas the maximum voltage across the inductor occurs at

$$\omega_L = \frac{1}{\ C \sqrt{ \tfrac{L}{\ C\ } - \tfrac{1}{2} R^2\ }\ } = \frac{\omega_0}{ \sqrt{ 1 - 2\zeta^2 } } \;,$$

where $\zeta = \frac{R}{2} \sqrt{ \frac{C}{L} }$ for a series RLC circuit, as shown above.

It holds: $\omega_C < \omega_0 < \omega_L$.

<a id="parallel circuit anchor"></a>

## parallel circuit

> ![RLC parallel circuit](../../archives/Wikimedia%20Commons/RLC%20parallel%20circuit%20v1.svg)
>
> __Figure 2.__ RLC parallel circuit
> _V_ – the voltage source powering the circuit
> _I_ – the current admitted through the circuit
> _R_ – the equivalent resistance of the combined source, load, and components
> _L_ – the inductance of the inductor component
> _C_ – the capacitance of the capacitor component

The properties of the parallel RLC circuit can be obtained from the [duality relationship](duality%20(electrical%20circuits).md) of electrical circuits and considering that the parallel RLC is the [dual impedance](dual%20impedance.md) of a series RLC. Considering this, it becomes clear that the differential equations describing this circuit are identical to the general form of those describing a series RLC.

For the parallel circuit, the attenuation _α_ is given by<sup>[\[18\]](#^ref-18)</sup>

$$\alpha = \frac{1}{\,2\,R\,C\,}$$

and the damping factor is consequently

$$\zeta = \frac{1}{\,2\,R\,} \sqrt{\frac{L}{C}~}\,~.$$

Likewise, the other scaled parameters, fractional bandwidth and _Q_ are also reciprocals of each other. This means that a wide-band, low-_Q_ circuit in one topology will become a narrow-band, high-_Q_ circuit in the other topology when constructed from components with identical values. The fractional bandwidth and _Q_ of the parallel circuit are given by

$$\begin{aligned} B_\mathrm{f} &= \frac{1}{\,R\,} \sqrt{\frac{L}{C}~} \\ Q &= R \sqrt{\frac{C}{L}~}\,~. \end{aligned}$$

Notice that the formulas here are the reciprocals of the formulas for the series circuit, given above.

### frequency domain

> ![Frequency response of a parallel RLC circuit.](../../archives/Wikimedia%20Commons/RLC%20parallel%20plot.svg)
>
> __Figure 3.__ Sinusoidal steady-state analysis. Normalised to _R_ = 1 [Ω](ohm.md), _C_ = 1 [F](farad.md), _L_ = 1 [H](henry%20(unit).md), and _V_ = 1 [V](volt.md).

The complex admittance of this circuit is given by adding up the admittances of the components:

$$\begin{aligned} \frac{1}{\,Z\,} &= \frac{1}{\,Z_L\,} + \frac{1}{\,Z_C\,}+\frac{1}{\,Z_R\,} \\ &= \frac{1}{\,j\,\omega\,L\,} + j\,\omega\,C + \frac{1}{\,R\,}\,.\end{aligned}$$

The change from a series arrangement to a parallel arrangement results in the circuit having a peak in impedance at resonance rather than a minimum, so the circuit is an anti-resonator.

The graph opposite shows that there is a minimum in the frequency response of the current at the resonance frequency $~\omega_0 = 1/\sqrt{\,L\,C~}~$ when the circuit is driven by a constant voltage. On the other hand, if driven by a constant current, there would be a maximum in the voltage which would follow the same curve as the current in the series circuit.

## other configurations

> ![RLC circuit with RL in series and C in parallel.](../../archives/Wikimedia%20Commons/RL%20series%20C%20parallel.svg)
>
> __Figure 4.__ Series RL, parallel C circuit with resistance in series with the inductor is the standard model for a self-resonant inductor

A series resistor with the inductor in a parallel LC circuit as shown in Figure 4 is a topology commonly encountered where there is a need to take into account the resistance of the coil winding and its self-capacitance. Parallel LC circuits are frequently used for [bandpass filtering](bandpass%20filter.md) and the _Q_ is largely governed by this resistance. The resonant frequency of this circuit is<sup>[\[19\]](#^ref-19)</sup>

$$\ \omega_0 = \sqrt{ \frac{1}{\ LC\ } - \left( \frac{R}{\ L\ } \right)^2 ~}\ .$$

This is the resonant frequency of the circuit defined as the frequency at which the admittance has zero imaginary part. The frequency that appears in the generalised form of the characteristic equation \(which is the same for this circuit as previously\)

$$\ s^2 + 2 \alpha s + {\omega'_0}^2 = 0\$$

is not the same frequency. In this case it is the natural, _undamped_ resonant frequency:<sup>[\[20\]](#^ref-20)</sup>

$$\ \omega'_0 \equiv \frac{1}{\ \sqrt{ LC ~}\ }\ .$$

The frequency _ω_<sub>max</sub>, at which the impedance magnitude is maximum, is given by<sup>[\[21\]](#^ref-21)</sup>

$$\ \omega_\mathrm{max} = \omega'_0\ \sqrt{ -\frac{1}{\ Q_L^2\ ~} + \sqrt{1 + \frac{2}{\ Q_L^2\ } ~} ~}\ ,$$

where $Q_{L} ≡ \frac{ {\omega}′_{0}L}{R}$ is the [quality factor](Q%20factor.md) of the coil. This can be well approximated by<sup>[\[21\]](#^ref-21)</sup>

$$\ \omega_\mathrm{max} \approx \omega'_0\ \sqrt{ 1 - \frac{1}{\ 2Q^4_L\ } ~}\ .$$

Furthermore, the exact maximum impedance magnitude is given by<sup>[\[21\]](#^ref-21)</sup>

$$\ |Z|_\mathrm{max} = \frac{ R Q_L^2 }{\ \sqrt{ 2Q_L\sqrt{Q_L^2 + 2\ } - \left( 2Q_L^2 + 1 \right) ~}\ } = \frac{ R Q_L }{\ \sqrt{ 2 \sqrt{1 + 2/Q_L^2\ } - \left( 2 + 1/Q_L^2 \right) ~}\ }\ .$$

For values of $\ Q_L \gg 1\ $, this can be well approximated by<sup>[\[21\]](#^ref-21)</sup>

$$\ |Z|_\mathrm{max} \approx R Q_L^2 \ .$$

> ![RLC circuit series circuit with R in parallel with C.](../../archives/Wikimedia%20Commons/L%20series%20RC%20parallel.svg)
>
> __Figure 5.__ Parallel RC, series L circuit with resistance in parallel with the capacitor

In the same vein, a resistor in parallel with the capacitor in a series LC circuit can be used to represent a capacitor with a lossy dielectric. This configuration is shown in Figure 5. The resonant frequency \(frequency at which the impedance has zero imaginary part\) in this case is given by<sup>[\[22\]](#^ref-22)</sup>

$$\ \omega_0 = \sqrt{ \frac{1}{\ LC\ } - \frac{1}{\ (RC)^2\ }\ }\ ,$$

while the frequency _ω_<sub>m</sub> at which the impedance magnitude is minimum is given by

$$\ \omega_\mathrm{m} =\omega'_0\ \sqrt{ -\frac{1}{\ Q_C^2\ } + \sqrt{ 1 + \frac{2}{\ Q_C^2\ }\ }\ }\ ,$$

where _Q<sub>C</sub>_ = _ω′_<sub>0</sub>_RC_.

## history

The first evidence that a capacitor could produce electrical oscillations was discovered in 1826 by French scientist [Felix Savary](Felix%20Savary.md).<sup>[\[23\]](#^ref-23)</sup><sup>[\[24\]](#^ref-24)</sup> He found that when a [Leyden jar](Leyden%20jar.md) was discharged through a wire wound around an iron needle, sometimes the needle was left magnetized in one direction and sometimes in the opposite direction. He correctly deduced that this was caused by a damped oscillating discharge current in the wire, which reversed the magnetization of the needle back and forth until it was too small to have an effect, leaving the needle magnetized in a random direction.

American physicist [Joseph Henry](Joseph%20Henry.md) repeated Savary's experiment in 1842 and came to the same conclusion, apparently independently.<sup>[\[25\]](#^ref-25)</sup><sup>[\[26\]](#^ref-26)</sup> British scientist [William Thomson](William%20Thomson,%201st%20Baron%20Kelvin.md) \(Lord Kelvin\) in 1853 showed mathematically that the discharge of a Leyden jar through an inductance should be oscillatory, and derived its resonant frequency.<sup>[\[23\]](#^ref-23)</sup><sup>[\[25\]](#^ref-25)</sup><sup>[\[26\]](#^ref-26)</sup>

British radio researcher [Oliver Lodge](Oliver%20Lodge.md), by discharging a large battery of Leyden jars through a long wire, created a tuned circuit with its resonant frequency in the audio range, which produced a [musical tone](musical%20tone.md) from the spark when it was discharged.<sup>[\[25\]](#^ref-25)</sup> In 1857, German physicist [Berend Wilhelm Feddersen](Berend%20Wilhelm%20Feddersen.md) photographed the spark produced by a resonant Leyden jar circuit in a rotating mirror, providing visible evidence of the oscillations.<sup>[\[23\]](#^ref-23)</sup><sup>[\[25\]](#^ref-25)</sup><sup>[\[26\]](#^ref-26)</sup> In 1868, Scottish physicist [James Clerk Maxwell](James%20Clerk%20Maxwell.md) calculated the effect of applying an [alternating current](alternating%20current.md) to a circuit with inductance and capacitance, showing that the response is maximum at the resonant frequency.<sup>[\[23\]](#^ref-23)</sup>

The first example of an electrical [resonance](resonance.md) curve was published in 1887 by German physicist [Heinrich Hertz](Heinrich%20Hertz.md) in his pioneering paper on the discovery of radio waves, showing the length of spark obtainable from his spark-gap LC resonator detectors as a function of frequency.<sup>[\[23\]](#^ref-23)</sup>

One of the first demonstrations of resonance between tuned circuits was Lodge's "syntonic jars" experiment around 1889<sup>[\[23\]](#^ref-23)</sup><sup>[\[25\]](#^ref-25)</sup> He placed two resonant circuits next to each other, each consisting of a Leyden jar connected to an adjustable one-turn coil with a spark gap. When a high voltage from an [induction coil](induction%20coil.md) was applied to one tuned circuit, creating sparks and thus oscillating currents, sparks were excited in the other tuned circuit only when the inductors were adjusted to resonance. Lodge and some English scientists preferred the term "_syntony_" for this effect, but the term "_resonance_" eventually stuck.<sup>[\[23\]](#^ref-23)</sup>

The first practical use for RLC circuits was in the 1890s in [spark-gap radio transmitters](spark-gap%20transmitter.md) to allow the receiver to be tuned to the transmitter. The first patent for a radio system that allowed tuning was filed by Lodge in 1897, although the first practical systems were invented in 1900 by Anglo Italian radio pioneer [Guglielmo Marconi](Guglielmo%20Marconi.md).<sup>[\[23\]](#^ref-23)</sup>

## applications

### variable tuned circuits

A very frequent use of these circuits is in the tuning circuits of analogue radios. Adjustable tuning is commonly achieved with a parallel plate [variable capacitor](variable%20capacitor.md) which allows the value of _C_ to be changed and tune to stations on different frequencies. For the [IF stage](intermediate%20frequency.md) in the radio where the tuning is preset in the factory, the more usual solution is an adjustable core in the inductor to adjust _L_. In this design, the core \(made of a high [permeability](permeability%20(electromagnetism).md) material that has the effect of increasing inductance\) is threaded so that it can be screwed further in, or screwed further out of the inductor winding as required.

### filters

|                                                                                                                                                                                                                                          |                                                                                                                                                                                                                                                |
| ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| > ![RLC circuit as a low-pass filter.](../../archives/Wikimedia%20Commons/RLC%20low-pass.svg) <br/> > <br/> > __Figure 6.__ RLC circuit as a low-pass filter                                                                             | > ![RLC circuit as a high-pass filter.](../../archives/Wikimedia%20Commons/RLC%20high-pass.svg) <br/> > <br/> > __Figure 7.__ RLC circuit as a high-pass filter                                                                                |
| > ![RLC circuit as a series band-pass filter.](../../archives/Wikimedia%20Commons/RLC%20series%20band-pass.svg) <br/> > <br/> > __Figure 8.__ RLC circuit as a series band-pass filter in series with the line                           | > ![RLC circuit as a parallel band-pass filter, shunting the line.](../../archives/Wikimedia%20Commons/RLC%20parallel%20band-pass.svg) <br/> > <br/> > __Figure 9.__ RLC circuit as a parallel band-pass filter in shunt across the line       |
| > ![RLC circuit as a series band-stop filter, in shunt with the line.](../../archives/Wikimedia%20Commons/RLC%20series%20band-stop.svg) <br/> > <br/> > __Figure 10.__ RLC circuit as a series band-stop filter in shunt across the line | > ![RLC circuit as a parallel band-stop filter, in series with the line.](../../archives/Wikimedia%20Commons/RLC%20parallel%20band-stop.svg) <br/> > <br/> > __Figure 11.__ RLC circuit as a parallel band-stop filter in series with the line |

In the filtering application, the resistor becomes the load that the filter is working into. The value of the damping factor is chosen based on the desired bandwidth of the filter. For a wider bandwidth, a larger value of the damping factor is required \(and vice versa\). The three components give the designer three degrees of freedom. Two of these are required to set the bandwidth and resonant frequency. The designer is still left with one which can be used to scale _R_, _L_ and _C_ to convenient practical values. Alternatively, _R_ may be predetermined by the external circuitry which will use the last degree of freedom.

#### low-pass filter

An RLC circuit can be used as a low-pass filter. The circuit configuration is shown in Figure 6. The corner frequency, that is, the frequency of the 3 dB point, is given by

$$\omega_\mathrm{c} = \frac{1}{\sqrt {LC} } \,.$$

This is also the bandwidth of the filter. The damping factor is given by<sup>[\[27\]](#^ref-27)</sup>

$$\zeta = \frac {1}{2R_L} \sqrt {\frac{L}{C} } \,.$$

#### high-pass filter

A high-pass filter is shown in Figure 7. The corner frequency is the same as the low-pass filter:

$$\omega_\mathrm{c} = \frac{1}{\sqrt {LC} } \,.$$

The filter has a stop-band of this width.<sup>[\[28\]](#^ref-28)</sup>

#### band-pass filter

A band-pass filter can be formed with an RLC circuit by either placing a series LC circuit in series with the load resistor or else by placing a parallel LC circuit in parallel with the load resistor. These arrangements are shown in Figures 8 and 9 respectively. The centre frequency is given by

$$\omega_\mathrm{c} = \frac{1}{\sqrt {LC} } \,,$$

and the bandwidth for the series circuit is<sup>[\[29\]](#^ref-29)</sup>

$$\Delta \omega = \frac {R_L}{L} \,.$$

The shunt version of the circuit is intended to be driven by a [high impedance](high%20impedance.md) source, that is, a [current source](current%20source.md). Under those conditions the bandwidth is<sup>[\[29\]](#^ref-29)</sup>

$$\Delta \omega = \frac {1}{C R_L} \,.$$

#### band-stop filter

Figure 10 shows a band-stop filter formed by a series LC circuit in shunt across the load. Figure 11 is a band-stop filter formed by a parallel LC circuit in series with the load. The first case requires a high impedance source so that the current is diverted into the resonator when it becomes low impedance at resonance. The second case requires a low impedance source so that the voltage is dropped across the antiresonator when it becomes high impedance at resonance.<sup>[\[30\]](#^ref-30)</sup>

### oscillators

For applications in oscillator circuits, it is generally desirable to make the attenuation \(or equivalently, the damping factor\) as small as possible. In practice, this objective requires making the circuit's resistance _R_ as small as physically possible for a series circuit, or alternatively increasing _R_ to as much as possible for a parallel circuit. In either case, the RLC circuit becomes a good approximation to an ideal [LC circuit](LC%20circuit.md). However, for very low-attenuation circuits \(high _Q_-factor\), issues such as dielectric losses of coils and capacitors can become important.

In an oscillator circuit

$$\alpha \ll \omega_0 \,,$$

or equivalently

$$\zeta \ll 1 \,.$$

As a result,

$$\omega_\mathrm{d} \approx \omega_0 \,.$$

### voltage multiplier

In a series RLC circuit at resonance, the current is limited only by the resistance of the circuit

$$I = \frac{V}{R}\,.$$

If _R_ is small, consisting only of the inductor winding resistance say, then this current will be large. It will drop a voltage across the inductor of

$$V_L = \frac{V}{R} \omega_0 L \,.$$

An equal magnitude voltage will also be seen across the capacitor but in antiphase to the inductor. If _R_ can be made sufficiently small, these voltages can be several times the input voltage. The voltage ratio is, in fact, the _Q_ of the circuit,

$$\frac{V_L}{V} = Q \,.$$

A similar effect is observed with currents in the parallel circuit. Even though the circuit appears as high impedance to the external source, there is a large current circulating in the internal loop of the parallel inductor and capacitor.

### pulse discharge circuit

An overdamped series RLC circuit can be used as a pulse discharge circuit. Often it is useful to know the values of components that could be used to produce a waveform. This is described by the form

$$I(t) = I_0\left(\,e^{-\alpha\,t} - e^{-\beta\,t}\right) \,.$$

Such a circuit could consist of an energy storage capacitor, a load in the form of a resistance, some circuit inductance and a switch – all in series. The initial conditions are that the capacitor is at voltage, _V_<sub>0</sub>, and there is no current flowing in the inductor. If the inductance _L_ is known, then the remaining parameters are given by the following – capacitance:

$$C = \frac{1}{~L\,\alpha\,\beta\,~} \,,$$

resistance \(total of circuit and load\):

$$R = L\,(\,\alpha + \beta\,) \,,$$

initial terminal voltage of capacitor:

$$V_0 = -I_0 L\,\alpha\,\beta\,\left(\frac{1}{\beta} - \frac{1}{\alpha}\right) \,.$$

Rearranging for the case where _R_ is known – capacitance:

$$C = \frac{~\alpha + \beta~}{R\,\alpha\,\beta} \,,$$

inductance \(total of circuit and load\):

$$L = \frac{R}{\,\alpha + \beta~} \,,$$

initial terminal voltage of capacitor:

$$V_0 = \frac{\,-I_0 R\,\alpha\,\beta~}{\alpha + \beta} \left(\frac{1}{\beta} - \frac{1}{\alpha}\right) \,.$$

## see also

- [RC circuit](RC%20circuit.md)
- [RL circuit](RL%20circuit.md)
- [LC circuit](LC%20circuit.md)
- [Linear circuit](linear%20circuit.md)
- [Telegrapher's equations](telegrapher's%20equations.md)

## notes

1. RLC response to driving voltage occurs at the frequency for lossless oscillation, $\ \frac{1}{\ 2 \pi \sqrt{L C\ } \ }\ $, even though loss resistance R may be present. The driven resonance does not occur at the damped free oscillation frequency, with a more complicated formula \(see below\) that produces a reduced value due to damping \(R\) which only applies to free oscillations \(no driving signal\). <a id="^lower-alpha-1"></a>^lower-alpha-1

## references

1. Kaiser, pp. 7.71–7.72 <a id="^ref-1"></a>^ref-1
2. <a id="CITEREFLong, Steve2004"></a> Long, Steve \(2004-04-15\) \[2002-01-17\]. Rodwell, Mark \(ed.\). ["Resonant circuits – resonators and _Q_"](http://www.ece.ucsb.edu/Faculty/rodwell/Classes/ece218b/notes/Resonators.pdf) \(PDF\). ECE145B / ECE 218B. _ece.ucsb.edu_ \(course notes\). Electrical & Computer Engineering. Santa Barbara, CA: [U.C. Santa Barbara](University%20of%20California%20Santa%20Barbara.md). Retrieved 2016-10-21. <a id="^ref-2"></a>^ref-2
3. Nilsson and Riedel, p. 308. <a id="^ref-3"></a>^ref-3
4. Agarwal and Lang, p. 641. <a id="^ref-4"></a>^ref-4
5. Agarwal and Lang, p. 646. <a id="^ref-5"></a>^ref-5
6. Irwin, pp. 217–220. <a id="^ref-6"></a>^ref-6
7. Agarwal and Lang, p. 656. <a id="^ref-7"></a>^ref-7
8. Nilsson and Riedel, pp. 287–288. <a id="^ref-8"></a>^ref-8
9. Irwin, p. 532. <a id="^ref-9"></a>^ref-9
10. Agarwal and Lang, p. 648. <a id="^ref-10"></a>^ref-10
11. Nilsson and Riedel, p. 295. <a id="^ref-11"></a>^ref-11
12. Humar, pp. 223–224. <a id="^ref-12"></a>^ref-12
13. Agarwal and Lang, p. 692. <a id="^ref-13"></a>^ref-13
14. Nilsson and Riedel, p. 303. <a id="^ref-14"></a>^ref-14
15. Irwin, p. 220. <a id="^ref-15"></a>^ref-15
16. This section is based on Example 4.2.13 from <a id="CITEREFDebnathBhatta2007"></a> Debnath, Lokenath; Bhatta, Dambaru \(2007\). _Integral Transforms and Their Applications_ \(2nd ed.\). Chapman & Hall/CRC. pp. 198–202. [ISBN](ISBN%20(identifier).md) [978-1-58488-575-7](https://en.wikipedia.org/wiki/Special:BookSources/978-1-58488-575-7). \(Some notations have been changed to fit the rest of this article.\) <a id="^ref-16"></a>^ref-16
17. Kumar and Kumar, _Electric Circuits & Networks_, p. 464. <a id="^ref-17"></a>^ref-17
18. Nilsson and Riedel, p. 286. <a id="^ref-18"></a>^ref-18
19. Kaiser, pp. 5.26–5.27 <a id="^ref-19"></a>^ref-19
20. Agarwal & Lang, p. 805. <a id="^ref-20"></a>^ref-20
21. <a id="CITEREFCartwrightJosephKaminsky2010"></a> Cartwright, K.V.; Joseph, E.; Kaminsky, E.J. \(2010\). ["Finding the exact maximum impedance resonant frequency of a practical parallel resonant circuit without calculus"](http://tiij.org/issues/issues/winter2010/files/TIIJ%20fall-winter%202010-PDW2.pdf) \(PDF\). _The Technology Interface International Journal_. __11__ \(1\): 26–34. <a id="^ref-21"></a>^ref-21
22. Kaiser, pp. 5.25–5.26. <a id="^ref-22"></a>^ref-22
23. <a id="CITEREFBlanchard1941"></a> Blanchard, Julian \(October 1941\). ["The History of Electrical Resonance"](https://archive.org/stream/bstj20-4-415#page/n13/mode/2up). _Bell System Technical Journal_. __20__ \(4\). USA: AT&T: 415. [Bibcode](bibcode%20(identifier).md):[1941BSTJ...20..415B](https://scixplorer.org/abs/1941BSTJ...20..415B). [doi](doi%20(identifier).md):[10.1002/j.1538-7305.1941.tb03608.x](https://doi.org/10.1002%2Fj.1538-7305.1941.tb03608.x). [S2CID](S2CID%20(identifier).md#S2CID) [51669988](https://api.semanticscholar.org/CorpusID:51669988). Retrieved 2013-02-25. <a id="^ref-23"></a>^ref-23
24. <a id="CITEREFSavary1827"></a> Savary, Felix \(1827\). "Memoirs sur l'Aimentation". _Annales de Chimie et de Physique_. __34__. Paris: Masson: 5–37. <a id="^ref-24"></a>^ref-24
25. <a id="CITEREFKimball1917"></a> Kimball, Arthur Lalanne \(1917\). [_A College Text-book of Physics_](https://books.google.com/books?id=CwmgAAAAMAAJ&pg=PA516) \(2nd ed.\). New York: Henry Hold. pp. 516–517. <a id="^ref-25"></a>^ref-25
26. <a id="CITEREFHuurdeman2003"></a> Huurdeman, Anton A. \(2003\). [_The Worldwide History of Telecommunications_](https://books.google.com/books?id=SnjGRDVIUL4C&pg=PA200). USA: Wiley-IEEE. pp. 199–200. [ISBN](ISBN%20(identifier).md) [0-471-20505-2](https://en.wikipedia.org/wiki/Special:BookSources/0-471-20505-2). <a id="^ref-26"></a>^ref-26
27. Kaiser, pp. 7.14–7.16. <a id="^ref-27"></a>^ref-27
28. Kaiser, p. 7.21. <a id="^ref-28"></a>^ref-28
29. Kaiser, pp. 7.21–7.27. <a id="^ref-29"></a>^ref-29
30. Kaiser, pp. 7.30–7.34. <a id="^ref-30"></a>^ref-30

## bibliography

- <a id="CITEREFAgarwalLang2005"></a> Agarwal, Anant; Lang, Jeffrey H. \(2005\). _Foundations of Analog and Digital Electronic Circuits_. Morgan Kaufmann. [ISBN](ISBN%20(identifier).md) [1-55860-735-8](https://en.wikipedia.org/wiki/Special:BookSources/1-55860-735-8).
- <a id="CITEREFHumar2002"></a> Humar, J. L. \(2002\). _Dynamics of Structures_. Taylor & Francis. [ISBN](ISBN%20(identifier).md) [90-5809-245-3](https://en.wikipedia.org/wiki/Special:BookSources/90-5809-245-3).
- <a id="CITEREFIrwin2006"></a> Irwin, J. David \(2006\). _Basic Engineering Circuit Analysis_. Wiley. [ISBN](ISBN%20(identifier).md) [7-302-13021-3](https://en.wikipedia.org/wiki/Special:BookSources/7-302-13021-3).
- <a id="CITEREFKaiser2004"></a> Kaiser, Kenneth L. \(2004\). _Electromagnetic Compatibility Handbook_. CRC Press. [ISBN](ISBN%20(identifier).md) [0-8493-2087-9](https://en.wikipedia.org/wiki/Special:BookSources/0-8493-2087-9).
- <a id="CITEREFNilssonRiedel2008"></a> Nilsson, James William; Riedel, Susan A. \(2008\). _Electric Circuits_. Prentice Hall. [ISBN](ISBN%20(identifier).md) [978-0-13-198925-2](https://en.wikipedia.org/wiki/Special:BookSources/978-0-13-198925-2).

|                                                                                                                                                                                                                                                                  |                                          |
| ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------: | ---------------------------------------- |
| __[Authority control databases](https://en.wikipedia.org/wiki/Help:Authority%20control) <!-- [![Edit this at Wikidata](../../archives/Wikimedia%20Commons/OOjs%20UI%20icon%20edit-ltr-progressive.svg)](https://www.wikidata.org/wiki/Q323477#identifiers) -->__ | - [GND](https://d-nb.info/gnd/4166982-4) |

> [Categories](https://en.wikipedia.org/wiki/Help:Category):
>
> - [Analog circuits](https://en.wikipedia.org/wiki/Category:Analog%20circuits)
> - [Electronic filter topology](https://en.wikipedia.org/wiki/Category:Electronic%20filter%20topology)
