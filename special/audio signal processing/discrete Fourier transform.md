---
aliases:
  - DFT
  - DFTs
  - discrete Fourier transform
  - discrete Fourier transforms
tags:
  - flashcard/active/special/audio_signal_processing/discrete_Fourier_transform
  - language/in/English
---

# discrete Fourier transform

- see: [general/discrete Fourier transform](../../general/discrete%20Fourier%20transform.md)

## definition

{@{The discrete Fourier transform \(DFT\)}@} {@{transforms a sequence of length $N$ into another sequence of length $N$}@}. It is defined by: {@{$$X[k] := \sum_{n = 0}^{N - 1} x[n] \cdot e^{-j 2\pi (k / N) n} = \sum_{n = 0}^{N - 1} x[n] \left(\cos(2 \pi (k / N) n) - j \sin(2 \pi (k / N) n) \right)$$}@}. <!--SR:!2028-10-06,1181,350!2030-02-18,1463,310!2028-01-03,711,424-->

The inverse discrete Fourier transform (IDFT) is {@{the inverse of DFT (duh)}@}. It {@{recovers the the original signal of length $N$ given a sequence of length $N$ transformed by DFT}@}. It is defined by: {@{$$x[n] := \frac 1 N \sum_{k = 0}^{N - 1} X[k] \cdot e^{j 2\pi (k / N) n} = \frac 1 N \sum_{k = 0}^{N - 1} X[k] \left(\cos(2 \pi (k / N) n) + j \sin(2 \pi (k / N) n) \right)$$}@}. One can see the formula is {@{almost the same as DFT}@}, except that {@{a factor of $1 / N$ is added, the input and output sequences are swapped, and the sign of the exponent is negated}@}. <!--SR:!2029-02-18,1288,350!fsrs,2030-11-08T00:00:00.000Z,1508,1508.2470443,2.49272837,2,10,0,0,2026-09-22T00:00:00.000Z!2027-09-23,802,290!2029-06-15,1379,350!2029-04-06,1325,350-->

The above formulas are {@{the most conventional way of writing them}@}. The only requirements for the formula of DFT and IDFT are that {@{the sign of the exponent is opposite (convention: $-$ for DFT, $+$ for IDFT) and the product of the two multiplication factors is $1 / N$ (convention: $1$ for DFT, $1 / N$ for IDFT)}@}. <!--SR:!2027-07-01,784,330!2029-06-12,1377,350-->

## properties

### periodicity

- see: [general/discrete Fourier transform § periodicity](../../general/discrete%20Fourier%20transform.md#periodicity)

The original sequence is {@{treated as $N$-periodic}@} by DFT. The transformed sequence is {@{also $N$-periodic}@}. Likewise, the DFT-transformed sequence is {@{treated as $N$-periodic}@} by IDFT. The recovered original sequence is {@{also $N$-periodic}@}. This is easily shown {@{directly from the definition}@}. <!--SR:!2028-07-24,1123,350!2029-07-07,1396,350!2029-01-22,1264,350!2029-02-21,1290,350!2030-05-28,1683,386-->

### expressing the inverse DFT in terms of the DFT

- see: [general/discrete Fourier transform § expressing the inverse DFT in terms of the DFT](../../general/discrete%20Fourier%20transform.md#expressing%20the%20inverse%20DFT%20in%20terms%20of%20the%20DFT)

Note that the formulas for DFT and IDFT are {@{extremely similar}@}. Indeed, one can {@{write the IDFT in terms of the DFT}@}. <!--SR:!2029-01-23,1265,350!2031-05-10,1942,386-->

### linearity

- see: [general/discrete Fourier transform § linearity](../../general/discrete%20Fourier%20transform.md#linearity)

The DFT is {@{a linear transform}@}. That is, {@{$$\mathcal{F}(\{a x_n + b y_n\})_k= a \mathcal{F}(\{x_n\})_k + b \mathcal{F}(\{y_n\})_k$$ for any complex numbers $a$ and $b$}@}. This can be shown {@{directly from the definition}@}. <!--SR:!2029-01-23,1270,366!2029-03-17,1312,366!2030-06-16,1697,386-->

### shift

- see: [general/discrete Fourier transform § shift theorem](../../general/discrete%20Fourier%20transform.md#shift%20theorem)

{@{Shifting the signal in the time domain to the right by $n_0$ samples}@} corresponds to {@{multiplying the signal in the frequency domain by $e^{-\frac{j 2\pi} N kn_0}$}@}. This can be shown {@{directly from the definition}@}. <!--SR:!2027-08-25,787,346!fsrs,2030-12-07T00:00:00.000Z,1580,1579.5748994,1,2,10,0,0,2026-08-10T00:00:00.000Z!2030-02-15,1601,386-->

This shift from the time domain to the frequency domain has an intuitive interpretation. Interpret the argument (angle) of the complex number for each frequency as {@{its time offset}@}. Shifting a signal to the right (with warping) in the time domain {@{increases the time offset for all frequencies}@}. This means the complex number for each frequency is {@{multiplied (rotated) by $e^{-\frac {j 2\pi} N k n_0}$, changing its argument (angle) while keeping its modulus (length) unchanged}@}. This corresponds to {@{shifting its corresponding complex sinusoid in the time domain to the right (with warping)}@}. <!--SR:!2030-02-02,1591,386!2027-02-20,697,346!2027-03-02,638,326!2027-02-27,635,326-->

By duality, {@{shifting the signal in the frequency to the right by $k_0$ samples}@} corresponds to {@{multiplying the signal in the time domain by $e^{\frac{j 2\pi} N n k_0}$ (notice there is no negative sign)}@}. This can also be shown {@{directly from the definition}@}. <!--SR:!2028-11-10,1149,366!2029-11-23,1480,346!fsrs,2033-07-21T00:00:00.000Z,2409,2408.81509375,1,2,10,0,0,2026-12-16T00:00:00.000Z-->

### symmetry

- see: [general/discrete Fourier transform § DFT of real and purely imaginary signals](../../general/discrete%20Fourier%20transform.md#DFT%20of%20real%20and%20purely%20imaginary%20signals)

If {@{the signal in the time domain is purely real}@}, then {@{the signal in the frequency domain is even conjugate symmetric, i.e. $$X[k] = X^*[-k]$$}@}. Interpreting this in {@{rectangular form}@}, {@{the real part is even symmetric while the imaginary part is odd symmetric (up to mod $2\pi$)}@}. Interpreting this in {@{polar form}@}, {@{the modulus (length) is even symmetric while the argument (angle) is odd symmetric (up to mod $2\pi$)}@}. <!--SR:!2031-08-29,2045,386!2030-10-04,1786,386!2030-05-25,1680,386!2028-06-08,1083,366!2028-10-15,1190,366!fsrs,2031-10-03T00:00:00.000Z,1918,1917.54534745,1,2,10,0,0,2026-07-03T00:00:00.000Z-->

Furthermore, if {@{the signal in the time domain is _additionally_ even symmetric}@}, then {@{the frequency domain is _additionally_ even symmetric}@}. Interpreting this in {@{rectangular form}@}, {@{the real part is even symmetric while the imaginary part is always zero}@}. Interpreting this in {@{polar form}@}, {@{the modulus (length) is even symmetric while the argument (angle) is always an integer multiple of $\pi$}@}. <!--SR:!2031-02-01,1882,386!2029-04-07,1328,366!2028-06-15,1090,366!2030-10-17,1796,386!2031-06-09,1972,386!2030-01-11,1573,386-->

### convolution

- see: [general/discrete Fourier transform § circular convolution theorem](../../general/discrete%20Fourier%20transform.md#circular%20convolution%20theorem)

{@{Convoluting two signals in the time domain}@} corresponds to {@{multiplying the two signals in the frequency domain}@}. That is, {@{$$\mathcal{F}(x * y) = XY \qquad x * y = \mathcal{F}^{-1}(XY)$$}@}. This is also easily shown {@{from the definition}@}. <!--SR:!2030-01-20,1581,386!2030-10-06,1787,386!2029-12-08,1546,386!2030-03-20,1626,386-->

To understand this convolution theorem, imagine two $N$-length signals {@{decomposed into two linear combinations of complex sinusoids $e^{-\frac {j 2\pi} N kn}$ with different frequency indices $k$}@}. Convolution of the two signals can also be {@{expressed as the _sliding dot product_ of one signal and the other signal going backwards in time}@}. That means the complex sinusoids are {@{multiplied into terms like $A_0 A_1 \sum_{n = 0}^{N - 1} e^{\frac{j 2\pi} N k_0 n} e^{\frac{j 2\pi} N k_1 (n' - n)}$}@}. Notice said terms can be rewritten as: {@{$$\begin{aligned} A_0 A_1 \sum_{n = 0}^{N - 1} e^{\frac{j 2\pi} N k_0 n} e^{\frac{j 2\pi} N k_1 (n' - n)} & = A_0 A_1 e^{\frac{j 2\pi } N k_1 n'} \sum_{n = 0}^{N - 1} e^{\frac{j 2\pi} N k_0 n} e^{-\frac{j 2\pi} N k_1 n} \\ & = A_0 A_1 e^{\frac{j 2\pi } N k_1 n'} \sum_{n = 0}^{N - 1} e^{\frac{j 2\pi} N k_0 n} \left( e^{\frac{j 2\pi} N k_1 n} \right)^* \\ & = A_0 A_1 e^{\frac{j 2\pi } N k_1 n'} \left\langle e^{\frac{j 2\pi} N k_0 n}, e^{\frac{j 2\pi} N k_1 n} \right\rangle && (\text{using the dot product that is linear in the 1st argument}) \end{aligned}$$}@}. Intuitively ({@{__rigorous in this case__}@}; left as an exercise), the dot product {@{between two complex sinusoids of different frequency indices ($k_0 \ne k_1$) cancels out while that of the same frequency index ($k_0 = k_1$) has their amplitudes multiplied together ($A_0 A_1$; $e^{\frac{j 2\pi } N k_1 n'}$ modifies the phase only)}@}. So {@{the product of the two signals in the frequency domain is the DFT of their convolution in the time domain}@}. <!--SR:!2029-11-25,1536,386!2027-11-27,933,366!2029-08-01,1406,366!2030-05-09,1666,386!2031-11-22,2118,386!2029-02-20,1293,366!2029-03-25,1324,366-->

### energy conservation

- see: [general/discrete Fourier transform § The Plancherel theorem and Parseval's theorem](../../general/discrete%20Fourier%20transform.md#The%20Plancherel%20theorem%20and%20Parseval's%20theorem)

"Energy" is {@{conserved after applying DFT or IDFT on a signal, up to a factor of $1 / N$}@}. "Energy" here means {@{the squared length of the vector when the sequence of values in a signal is treated as a vector}@}. Mathematically, this is: {@{$$\sum_{n = 0}^{N - 1} \lvert x[n]\rvert^2 = \frac 1 N \sum_{k = 0}^{N - 1} \lvert X[k] \rvert^2$$}@}. <!--SR:!2030-09-24,1782,393!2028-10-09,1184,373!2029-05-03,1353,373-->

## interpretation

Usually, the original sequence is {@{in the time domain, i.e. it represents the (complex) amplitude as a function of time}@}. Then, the transformed sequence is {@{in the frequency domain, i.e. it represents the (complex) amplitude as a function of frequency}@}. The $k$-th value of the transformed sequence represents a frequency of {@{$\frac k {TN}$ or $\frac {k f_s} N$}@}. That is, each value of the transformed value is separated by {@{$\frac 1 {TN}$ (the reciprocal of the duration of the input sequence) or $\frac {f_s} N$ (the ratio of sampling frequency over the number of sequences)}@}. <!--SR:!2028-06-04,1079,350!2027-02-23,695,330!2028-06-23,959,270!2028-01-10,933,330-->

Each element $x[n]$ in the original sequence represents {@{the (complex) amplitude at time $nT$}@}. Likewise, each {@{element $X[k]$ in the transformed sequence}@} represents {@{the (complex) amplitude of the complex sinusoid $\left(e^{j 2\pi (k / N) n} \right)$ of cycle frequency $k / N$}@} (__cycle frequency__: {@{$k$ cycles of the complex sinusoid per $N$ sample}@}; the __actual frequency__ is {@{$\frac k {TN}$ or $\frac {k f_s} N$}@}) in {@{the original sequence}@}. This also shows a $N$-periodic discrete signal can always be represented by {@{the sum of $N$ complex sinusoidal components via DFT}@}. <!--SR:!2028-11-23,1219,350!2028-12-09,1060,270!2028-11-22,1218,350!fsrs,2028-09-14T00:00:00.000Z,787,786.69562815,1,2,8,0,0,2026-07-20T00:00:00.000Z!fsrs,2028-01-19T02:05:36.905Z,590,589.81954038,1,2,8,0,0,2026-06-08T02:05:36.905Z!2027-10-15,504,413!fsrs,2028-09-19T00:00:00.000Z,791,791.36012753,1,2,8,0,0,2026-07-21T00:00:00.000Z-->

### components

DFT can also be treated as {@{a dot (scalar) product of the original sequence and a complex sinusoid of various frequencies}@}: {@{$$\begin{aligned} s_k[n] & := e^{j 2\pi (k / N) n} = \left(e^{-j 2\pi (k / N) n} \right)^* \\ X[k] & := \sum_{k = 0}^{N - 1} x[n] \cdot e^{-j 2\pi (k / N) n} = \sum_{k = 0}^{N - 1} x[n] \cdot s_k^*[n] = \langle x, s_k \rangle \end{aligned}$$}@}. This shows DFT can {@{extract the complex sinusoidal component of cycle frequency $k / N$ from the original signal}@}. Likewise, IDFT can also be treated as {@{a dot (scalar) product of the transformed sequence and a complex sinusoidal component (in the frequency domain) of cycle frequency $-k / N$}@}. <!--SR:!2027-04-18,734,330!2027-08-27,841,330!fsrs,2031-12-29T00:00:00.000Z,1943,1943.37524027,1,2,10,0,0,2026-09-03T00:00:00.000Z!2027-12-15,806,290-->

To see why DFT can extract complex sinusoidal components from any signal, consider {@{applying DFT on a complex sinusoid}@}. The complex sinusoid of cycle frequency $k_0 / N$ is defined as: {@{$$s_{k_0}[n] := e^{j 2\pi (k_0 / N) n} \qquad n = 0, \ldots, N - 1$$}@}. Applying DFT: {@{$$\begin{aligned} S_{k_0}[k] & := \sum_{n = 0}^{N - 1} s_{k_0}[n] \cdot e^{-j 2\pi (k / N) n} \\ & = \sum_{n = 0}^{N - 1} e^{j 2\pi (k_0 / N) n} \cdot e^{-j 2\pi (k / N) n} \\ & = \sum_{n = 0}^{N - 1} e^{j 2\pi ((k_0 - k) / N) n} \\ & = \frac {1 - e^{j 2\pi (k_0 - k)} } {1 - e^{j 2\pi ((k_0 - k) / N)} } && (\text{sum of geometric sequence when }k_0 \not\equiv k \pmod N) \end{aligned}$$}@}. When {@{$k_0 \not\equiv k \pmod N$}@}, then the numerator is {@{zero, nothing that $k_0 - k$ is an nonzero integer, so $e^{j 2\pi (k_0 - k)} = 1$}@}. The denominator is {@{nonzero, as $k_0 - k$ is not evenly divided by $N$, thus $e^{j 2\pi (k_0 - k)} \ne 1$}@}. Finally {@{$S_{k_0}[k] = 0$}@}. When {@{$k_0 \equiv k \pmod N$ (i.e. the difference is evenly divided by $N$)}@}, {@{the sum of geometric sequence cannot be applied and we need to go back up one step}@}. This is because {@{now both the numerator and denominator are both zero}@}, caused by that {@{the sum sequence is no longer a geometric sequence but a constant sequence instead}@}. In this case, it is {@{obvious that the each term of the sum in that previous step is $1$}@}, so {@{$S_{k_0}[k_0 + Nx] = N \quad x \in \mathbb Z$}@}. This also explains why {@{the transformed sequence is $N$-periodic}@}. When the complex sinusoid has {@{an (complex) amplitude of $A$}@}, then {@{the resulting value is also multiplied by $A$, i.e. $S_{k_0}[k_0 + Nx] = AN \quad x \in \mathbb Z$}@}. Likewise, IDFT have properties analogous to above. An important difference is {@{the resulting value becomes $s_{n_0}[-n_0 + Nx] = A \quad x \in \mathbb Z$ instead}@}. <!--SR:!2028-04-12,1043,350!2028-11-24,1220,350!2029-11-27,1413,310!2030-07-15,1572,310!2029-07-27,1412,350!2028-06-02,1000,330!2029-09-03,1441,350!fsrs,2031-09-13T00:00:00.000Z,1867,1867.23971649,1,2,10,0,0,2026-08-03T00:00:00.000Z!2029-02-17,1287,350!2028-10-10,1185,350!2028-06-10,1017,310!2029-04-11,1328,350!2029-06-01,1272,310!2028-09-12,1163,350!2028-05-01,1003,310!fsrs,2031-12-25T00:00:00.000Z,1940,1940.07334052,1,2,10,0,0,2026-09-02T00:00:00.000Z!fsrs,2032-01-08T00:00:00.000Z,1841,1841.31678637,1.98030797,2,10,0,0,2026-12-24T00:00:00.000Z-->

Another property of DFT is that {@{it is linear}@}. That is, {@{adding multiple signals together and applying DFT}@} yields {@{the same result as applying DFT on multiple signals individually and then adding the DFTs}@}. (This can be proved easily and left as an exercise.) With the above two properties, one can see {@{the sum of multiple complex sinusoids can be extracted using DFT}@}. Finally, one more thing to know (given here and not proven here) is that {@{any (discrete complex) signal of length $N$ can be exactly decomposed into $N$ complex sinusoids}@}. So this is why DFT can extract complex sinusoidal components from any (discrete complex) signal. For IDFT, {@{the same applies}@}. <!--SR:!2028-08-14,1139,350!2028-07-29,1042,330!2029-03-05,1302,350!2029-08-23,1433,350!2028-07-26,1125,350!fsrs,2031-10-05T00:00:00.000Z,1754,1754.236174,1,2,10,0,0,2026-12-16T00:00:00.000Z-->

For {@{real sinusoids}@}, it is also easy to derive their DFT as {@{they can be written as a sum of 2 complex sinusoids with opposing frequencies}@}. For example, {@{a real cosine wave of cycle frequency $k_0 / N$: $$\cos_{k_0}[n] := A \cos(2\pi (k_0 / N) n) \qquad n = 0, \ldots, N - 1$$}@} can be written as {@{the weighted sum of 2 complex sinusoids with cycle frequency $k_0 / N$ and $-k_0 / N$}@}: {@{$$\cos_{k_0}[n] = A \cos(2\pi (k_0 / N) n) = \frac {A e^{j 2\pi (k_0 / N) n} } 2 + \frac {A e^{-j 2\pi (k_0 / N) n} } 2 \,.$$}@} By linearity, the nonzero DFT values are {@{$$\begin{aligned} \operatorname{Cos}_{k_0}[k_0] & = \frac {AN} 2 \\ \operatorname{Cos}_{k_0}[-k_0] = \operatorname{Cos}_{k_0}[N - k_0] & = \frac {AN} 2 \,. \end{aligned}$$}@} For {@{a real sine wave of cycle frequency $k_0 / N$: $$\sin_{k_0}[n] := A \sin(2 \pi (k_0 / N) n) \qquad n = 0, \ldots, N - 1 \,,$$}@} it can also be expressed as {@{the weighted sum of 2 complex sinusoids with cycle frequency $k_0 / N$ and $-k_0 / N$}@}: {@{$$\sin_{k_0}[n] := A \sin(2 \pi (k_0 / N) n) = \frac {A e^{j 2\pi (k_0 / N) n} } {2j} - \frac {A e^{-j 2\pi (k_0 / N) n} } {2j} \,.$$}@} By linearity, the nonzero DFT values are {@{$$\begin{aligned} \operatorname{Sin}_{k_0}[k_0] & = \frac {AN} {2j} = -j \frac {AN} 2 \\ \operatorname{Sin}_{k_0}[-k_0] = \operatorname{Sin}_{k_0}[N - k_0] & = -\frac {AN} {2j} = j \frac {AN} 2 \,. \end{aligned}$$}@} For IDFT, {@{the same applies}@}, except that {@{the IDFT values are divided by $N$ \(no $N$ in the resulting values\), and each occurrence of $j$ is replaced by $-j$}@}. <!--SR:!2028-06-03,1078,350!2027-03-16,721,330!2028-09-25,915,310!2029-10-10,1365,310!fsrs,2032-01-03T00:00:00.000Z,1947,1946.67638323,1,2,10,0,0,2026-09-04T00:00:00.000Z!2028-01-17,940,330!2027-03-14,569,250!2028-09-05,927,270!2028-12-21,1050,290!fsrs,2030-04-19T09:57:37.688Z,1405,1404.53959338,2.98092302,2,10,0,0,2026-06-14T09:57:37.688Z!fsrs,2028-08-27T00:00:00.000Z,773,772.6769129,1,2,8,0,0,2026-07-16T00:00:00.000Z!fsrs,2028-01-19T02:05:27.918Z,590,589.81954038,1,2,8,0,0,2026-06-08T02:05:27.918Z-->

Note that if {@{you try to use Python to repeat the above mathematical proofs}@}, you may {@{find that the DFT is nonzero at more than 2 points}@}. A common mistake that causes the above is that {@{$k_0$ is not an integer}@}. However, even if the common mistake is fixed, {@{there may still be very tiny nonzero values apart from those 2 points}@}. This is because {@{decimal numbers in Python are represented by floating points}@}, which {@{cannot represent the decimal numbers exactly}@}, causing {@{quantization error}@}. This is {@{not fixable, unfortunately}@}. <!--SR:!2029-07-01,1392,350!2028-10-13,1188,350!2028-05-12,1056,350!2028-05-26,1070,350!2029-02-15,1284,350!2028-10-29,1201,350!2028-01-02,710,424!2028-01-09,717,424-->

## spectrums

{@{The magnitude spectrum}@} is {@{the transformed signal under the modulus operation $\lvert X \rvert$ (length of the complex amplitude)}@}. For easier visualization, the magnitude may be {@{in logarithm scale}@}. The magnitude, intuitively, represents {@{the loudness of the complex sinusoid of a given frequency}@}. <!--SR:!2029-06-21,1383,350!2029-03-21,1310,350!2029-03-10,1300,350!2027-03-22,723,330-->

{@{The phase spectrum}@} is {@{the transformed signal under the argument operation $\operatorname{arg}(X)$ (angle of the complex amplitude)}@}. The phase, intuitively, represents {@{the time offset of the complex sinusoid of a given frequency}@}. <!--SR:!2029-07-23,1416,373!2029-07-20,1416,373!2031-12-11,2137,393-->

### decibel

- see: [general/decibel](../../general/decibel.md)

It is often more helpful to plot the magnitude spectrum in {@{a logarithmic scale to show small differences well}@}. {@{The decibel (dB)}@} is often used. The magnitude values can be converted into decibels using the following equation: {@{$$A_{\mathrm{dB} } = 20 \cdot \log_{10} (A_{\mathrm{abs} }) \,.$$}@} <!--SR:!2028-05-09,1072,373!2031-01-14,1870,393!2029-06-20,1376,373-->

### phase unwrapping

- see: [`np.unwrap`](https://numpy.org/doc/stable/reference/generated/numpy.unwrap.html)

To make the phase spectrum {@{less jumpy (more continuous)}@}, the phase may be {@{wrapped around $2\pi$ such that the difference from the previous phase is not more than $\pi$}@} \(see {@{[`np.unwrap`](https://numpy.org/doc/stable/reference/generated/numpy.unwrap.html)}@}\). <!--SR:!2030-07-04,1717,393!2029-09-15,1380,373!2028-06-28,757,432-->

## zero padding

Zero padding refers to {@{adding an arbitrary number of zero values to a signal in the time or frequency domain in the middle, assuming the indices are from $0$ to $N - 1$; or on both ends symmetrically, assuming the indices are centered around $0$}@}. This is the {@{_zero-centered_ variant}@}, which is {@{more natural with respect to the mathematics of DFT}@} and {@{can be applied to the frequency [spectrum](#spectrums) of a real signal (the other variant makes the originally real signal have imaginary components)}@}. The resulting phase (angle) spectrum of the signal is also {@{not offsetted}@}, allowing us to {@{obtain a very smooth phase spectrum after [unwrapping](#phase%20unwrapping)}@}. <!--SR:!2027-07-26,809,353!2029-01-05,1252,373!2031-07-20,2013,393!2027-12-02,913,353!2028-10-02,1177,373!2028-11-10,1213,373-->

The other variant is {@{the _causal_ variant}@}, which {@{adds an arbitrary number of zero values to a signal in the time or frequency domain at the end, assuming the indices are from $0$ to $N - 1$}@}. <!--SR:!2031-11-01,2103,393!2029-05-09,1341,373-->

The effect of {@{zero padding a signal in the time domain}@} is that {@{its corresponding DFT has its values interpolated such that it has the same number of values as the signal in the time domain, similar to scaling up an image}@}. Common reasons for zero padding the signal in the time domain include {@{interpolating the signal in the frequency domain and making the number of signal samples a power of two so that fast Fourier transform (FFT) can be applied to it}@}. <!--SR:!2028-05-28,1072,373!2031-02-27,1771,333!2028-06-16,1091,373-->

By duality, zero padding a signal in the frequency domain corresponds to {@{interpolating the signal in the time domain}@}. <!--SR:!2029-04-22,1343,373-->

Zero padding can {@{make the input size suitable}@} for {@{[fast Fourier transform](#fast%20Fourier%20transform) (FFT)}@}. It can also be used to {@{minimize the energy spread (the spread of values into adjacent frequencies in the frequency domain) of the resulting DFT}@} for {@{a signal made of a combination of sinusoidal waves}@}. <!--SR:!2030-02-24,1609,393!2028-09-03,1159,373!2027-10-17,867,353!2027-07-18,801,353-->

## fast Fourier transform

- see: [general/fast Fourier transform](../../general/fast%20Fourier%20transform.md)

Fast Fourier transform (__FFT__) is {@{a fast algorithm for computing the DFT of a signal}@}. It works by {@{breaking down DFT of a long signal into several DFTs of shorter signals recursively}@}. <!--SR:!2030-04-25,1660,393!2029-04-17,1338,373-->

Its time complexity, that is {@{how the running time grows with input size}@}, is {@{$O(n \log n)$, instead of $O(n^2)$ for DFT computed by its definition}@}. This means {@{for large input sizes, much time can be saved}@}. So in practice, {@{FFT is used over the traditional DFT}@}. <!--SR:!2031-10-19,2090,393!2029-07-22,1416,373!2028-12-29,1253,373!2028-08-05,1136,373-->

The most common form of FFT is {@{the Cooley–Tukey algorithm}@} that {@{divides the signal into 2 equal-length signals recursively}@}, so {@{it requires the input size to be a power of 2}@}. This can be fixed using {@{[zero padding](#zero%20padding)}@}. This algorithm also has {@{other variants that divide the signal into arbitrary many equal-length signals recursively}@}, but this will not be discussed here. <!--SR:!2028-04-27,1057,373!2029-05-12,1358,373!2028-10-22,1197,373!2028-07-04,1109,373!2029-02-22,1295,373-->

Note that when {@{zero padding a signal for FFT}@}, it is important to {@{apply the zero-centered variant instead of the causal one}@}. (The reason is mentioned above already.) <!--SR:!2029-08-02,1426,373!2031-09-12,2063,393-->

Note that FFT is fundamentally {@{the same thing as DFT}@}, with the only difference being {@{how the values are actually computed}@}. <!--SR:!2029-01-04,1261,373!2027-04-11,743,353-->
