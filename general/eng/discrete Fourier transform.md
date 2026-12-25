---
aliases:
  - DFT
  - discrete Fourier transform
  - discrete Fourier transforms
tags:
  - flashcard/active/general/eng/discrete_Fourier_transform
  - language/in/English
---

# discrete Fourier transform

_Not to be confused with the [discrete-time Fourier transform](discrete-time%20Fourier%20transform.md)._

In [mathematics](mathematics.md), {@{the __discrete Fourier transform__ (__DFT__)}@} converts {@{a finite sequence of equally-spaced [samples](sampling%20(signal%20processing).md) of a [function](function%20(mathematics).md)}@} into {@{a same-length sequence of equally-spaced samples of the [discrete-time Fourier transform](discrete-time%20Fourier%20transform.md) (DTFT)}@}, which is {@{a [complex-valued](complex%20number.md) function of frequency}@}. The interval at which the DTFT is sampled is {@{the reciprocal of the duration of the input sequence}@}. {@{An inverse DFT (IDFT)}@} is {@{a [Fourier series](Fourier%20series.md), using the DTFT samples as coefficients of [complex](complex%20number.md) [sinusoids](sine%20wave.md) at the corresponding DTFT frequencies}@}. It has {@{the same sample-values as the original input sequence}@}. The DFT is therefore said to be {@{a [frequency domain](frequency%20domain.md) representation of the original input sequence}@}. If {@{the original sequence spans all the non-zero values of a function (i.e. the function has one copy of the original sequence and zero everywhere else)}@}, its DTFT is {@{continuous (and periodic), and the DFT provides discrete samples of one cycle}@}. If {@{the original sequence is one cycle of a periodic function}@}, {@{the DFT provides all the non-zero values of one DTFT cycle}@}. <!--SR:!2027-04-18,746,330!2029-03-27,1121,290!2028-05-19,1074,350!2029-12-20,1423,310!2029-02-06,1279,350!2028-06-04,1035,310!2027-01-08,674,330!2029-03-17,1281,330!2027-08-14,773,290!2027-12-31,821,290!2031-08-14,1936,330!2029-04-06,1327,350!fsrs,2028-07-06T00:00:00.000Z,702,701.98388208,1,2,8,0,0,2026-08-04T00:00:00.000Z-->

> [!tip] tips
>
> - interpretation of the DFT of a sequence ::@:: The modulus (length) of the complex number for each frequency is the amplitude (e.g. loudness) of that frequency. The argument (angle) of the complex number for each frequency is the phase (e.g. time offset) of that frequency. <!--SR:!2031-03-28,1928,386!2027-08-26,804,346-->

## definition

The _discrete Fourier transform_ {@{transforms a [sequence](sequence.md) of _N_ [complex numbers](complex%20number.md) $\set{\mathbf x_n} := x_0, x_1, \ldots, x_{N−1}$}@} into {@{another sequence of complex numbers, $\set{\mathbf X_k} := X_0, X_1, \ldots, X_{N−1}$}@}, which is defined by: <!--SR:!2029-03-18,1313,366!2027-09-24,621,408-->

> {@{__discrete Fourier transform (Eq. 1)__}@}
>
> {@{$$X_k = \sum_{n = 0}^{N - 1} x_n \cdot e^{-i2\pi \frac k N n}$$}@} <!--SR:!2029-05-25,1365,350!fsrs,2030-11-25T00:00:00.000Z,1619,1619.24848092,1.98030797,2,10,0,0,2026-06-20T00:00:00.000Z-->

The transform is sometimes denoted by {@{$\mathcal F$, as in $\mathbf X = \mathcal F\set{\mathbf x}$ or $\mathcal F(\mathbf x)$ or $\mathcal F \mathbf x$}@}. <!--SR:!2028-12-31,1249,350-->

__Eq.1__ can be {@{interpreted or derived in various ways}@}, for example: <!--SR:!2027-02-05,695,330-->

- discrete Fourier transform & discrete-time Fourier transform ::@:: It completely describes the [discrete-time Fourier transform](discrete-time%20Fourier%20transform.md) (DTFT) of an $N$-periodic sequence, which comprises only discrete frequency components. ([Using the DTFT with periodic data](discrete-time%20Fourier%20transform.md#periodic%20data)) <!--SR:!2029-07-26,1324,310!fsrs,2031-09-16T00:00:00.000Z,1877,1877.19345695,1,2,10,0,0,2026-07-27T00:00:00.000Z-->
- discrete Fourier transform & sampling ::@:: It can also provide uniformly spaced samples of the continuous DTFT of a finite length sequence. The sampling interval is the reciprocal of the duration of the input sequence. ([§ sampling the DTFT](discrete-time%20Fourier%20transform.md#sampling%20the%20DTFT)) <!--SR:!2028-12-30,1170,310!fsrs,2033-12-17T00:00:00.000Z,2557,2557.38964141,1,2,10,0,0,2026-12-17T00:00:00.000Z-->
- discrete Fourier transform & complex sinusoid ::@:: It is the [cross correlation](cross-correlation.md) of the _input_ sequence, $x_n$, and a complex sinusoid at frequency $k / N$ (angular frequency $2 \pi k / N$). Thus it acts like a [matched filter](matched%20filter.md) for that frequency. <!--SR:!2027-12-14,863,290!2028-03-11,926,290-->
- discrete Fourier transform & Fourier series ::@:: It is the discrete analog of the formula for the coefficients of a [Fourier series](Fourier%20series.md): $$C_k = \frac 1 P \int_P \! x(t) e^{-i2\pi \frac k P t} \,\mathrm{d}t \,.$$  The above equation corresponds to the discrete analog in the following ways: $x(0), x(1 / N), \ldots, x(1 - 1 / N)$ corresponds to $x_0, x_1, \ldots, x_{N - 1}$. $P$ corresponds to $1$. $t$ corresponds to $n / N$. The $k / P$ expression also hints at why the sampling interval of the frequency domain is the reciprocal of the duration of the input sequence. <!--SR:!2027-06-15,475,210!fsrs,2031-10-11T00:00:00.000Z,1752,1751.5734853,2.98092302,2,10,0,0,2026-12-24T00:00:00.000Z-->

__Eq.1__ can also be evaluated {@{outside the domain $k \in [0 , N - 1]$, and that extended sequence is $N$-[periodic](periodic%20sequence.md)}@}. Accordingly, other sequences of $N$ indices are sometimes used, such as {@{$\left[-\frac N 2,\frac N 2 - 1 \right]$ (if $N$ is even) and $\left[-\frac {N - 1} 2,\frac {N - 1} 2 \right]$ (if $N$ is odd)}@}, which amounts to {@{swapping the left and right halves of the result of the transform}@}. <!--SR:!2027-09-02,853,330!fsrs,2030-04-24T00:00:00.000Z,1407,1407.45616282,2.98092302,2,10,0,0,2026-06-17T00:00:00.000Z!2029-06-29,1309,310-->

The inverse transform is given by:

> {@{__inverse discrete Fourier transform (Eq.2)__}@}
>
> {@{$$x_n = \frac 1 N \sum_{k = 0}^{N - 1} X_k \cdot e^{i 2\pi \frac k N n}$$}@} <!--SR:!fsrs,2030-10-18T00:00:00.000Z,1532,1532.18736077,2.98092302,2,10,0,0,2026-08-08T00:00:00.000Z!fsrs,2028-12-25T00:00:00.000Z,834,834.45546171,6.50003372,2,10,0,0,2026-09-13T00:00:00.000Z-->

__Eq.2__ is {@{also $N$-periodic (in index $n$)}@}. In __Eq.2__, each $X_k$ is {@{a complex number whose polar coordinates}@} are {@{the amplitude and phase of a complex sinusoidal component $\left(e^{i 2\pi \frac k N n}\right)$ of function $x_n$}@}. \(see {@{[discrete Fourier series](discrete%20Fourier%20series.md)}@}\) {@{The sinusoid's [frequency](frequency.md)}@} is {@{$k$ cycles per $N$ samples}@}. <!--SR:!2029-02-19,1292,350!2028-12-22,1050,290!2027-10-25,882,330!fsrs,2028-05-13T00:00:00.000Z,664,663.84023351,1,2,8,0,0,2026-07-19T00:00:00.000Z!fsrs,2028-05-19T00:00:00.000Z,669,668.62609436,1,2,8,0,0,2026-07-20T00:00:00.000Z!fsrs,2028-05-24T00:00:00.000Z,673,673.406745,1,2,8,0,0,2026-07-21T00:00:00.000Z-->

{@{The normalization factor multiplying the DFT and IDFT (here $1$ and $\frac 1 N$) and the signs of the exponents}@} are {@{the most common [conventions](sign%20convention.md)}@}. The only actual requirements of these conventions are that {@{the DFT and IDFT have opposite-sign exponents and that the product of their normalization factors be $\frac 1 N$}@}. {@{An uncommon normalization of $\sqrt{\frac 1 N}$ for both the DFT and IDFT}@} makes {@{the transform-pair unitary}@}. <!--SR:!2028-11-15,1215,350!2028-10-07,1182,350!2029-04-05,1324,350!fsrs,2032-09-30T00:00:00.000Z,2176,2176.00872736,1,2,10,0,0,2026-10-16T00:00:00.000Z!2031-10-12,1987,330-->

## properties

### linearity

The DFT is {@{a linear transform}@}, i.e. if {@{${\mathcal {F} }(\{x_{n}\})_{k}=X_{k}$ and ${\mathcal {F} }(\{y_{n}\})_{k}=Y_{k}$}@}, then {@{for any complex numbers $a,b$: $${\mathcal {F} }(\{ax_{n}+by_{n}\})_{k}=aX_{k}+bY_{k}$$}@}. <!--SR:!2029-10-29,1511,376!2030-05-16,1667,376!2030-06-10,1686,376-->

### time and frequency reversal

Reversing the time (i.e. {@{replacing $n$ by $N-n$}@}) in $x_{n}$ corresponds to {@{reversing the frequency (i.e. $k$ by $N-k$)}@}. Mathematically, if $\{x_{n}\}$ represents the vector __x__ then {@{$${\mathcal {F} }(\{x_{n}\})_{k}=X_{k} \implies {\mathcal {F} }(\{x_{N-n}\})_{k}=X_{N-k}$$}@}. <!--SR:!2028-06-05,1088,356!2028-09-02,1158,356!2031-01-02,1852,376-->

### conjugation in time

Mathematically: {@{$${\mathcal {F} }(\{x_{n}\})_{k}=X_{k} \implies {\mathcal {F} }(\{x_{n}^{*}\})_{k}=X_{N-k}^{*}$$}@}. <!--SR:!fsrs,2030-11-09T00:00:00.000Z,1540,1539.74216533,1,2,10,0,0,2026-08-22T00:00:00.000Z-->

### real and imaginary part

This table shows {@{some mathematical operations on $x_{n}$ in the time domain}@} and {@{the corresponding effects on its DFT $X_{k}$ in the frequency domain}@}. <!--SR:!fsrs,2033-02-09T00:00:00.000Z,2309,2308.59836239,1,2,10,0,0,2026-10-15T00:00:00.000Z!fsrs,2026-12-28T00:00:00.000Z,66,65.62422648,1,2,2,0,0,2026-10-23T00:00:00.000Z-->

| property                    | time domain $x_{n}$                                | frequency domain $X_{k}$                           |
| --------------------------- | -------------------------------------------------- | -------------------------------------------------- |
| real part in time           | $$\operatorname {Re} {\left(x_{n}\right)}$$        | $${\frac {1}{2} }\left(X_{k}+X_{N-k}^{*}\right)$$  |
| imaginary part in time      | $$\operatorname {Im} {\left(x_{n}\right)}$$        | $${\frac {1}{2i} }\left(X_{k}-X_{N-k}^{*}\right)$$ |
| real part in frequency      | $${\frac {1}{2} }\left(x_{n}+x_{N-n}^{*}\right)$$  | $$\operatorname {Re} {\left(X_{k}\right)}$$        |
| imaginary part in frequency | $${\frac {1}{2i} }\left(x_{n}-x_{N-n}^{*}\right)$$ | $$\operatorname {Im} {\left(X_{k}\right)}$$        |

> __flashcards__
>
> - real part in time ::@:: frequency: $$\frac 1 2 (X_k + X^*_{N - k})$$ <!--SR:!2028-08-20,1148,356!2028-10-27,1202,356-->
> - imaginary part in time ::@:: frequency: $$\frac 1 {2i} (X_k - X^*_{N - k})$$ <!--SR:!2027-09-14,837,316!2029-01-08,1240,356-->
> - real part in frequency ::@:: time: $$\frac 1 2 (x_n + x^*_{N - n})$$ <!--SR:!2030-06-22,1630,336!2030-01-10,1569,376-->
> - imaginary part in frequency ::@:: time: $$\frac 1 {2i} (x_n - x^*_{N - n})$$ <!--SR:!2027-08-15,624,316!2027-04-13,689,336-->

### orthogonality

The vectors {@{$u_{k}=\left[\left.e^{ {\frac {i2\pi }{N} }kn}\;\right|\;n=0,1,\ldots ,N-1\right]^{\mathsf {T} }$}@} form {@{an [orthogonal basis](orthogonal%20basis.md) over the set of _N_-dimensional complex vectors}@}: {@{$$u_{k}^{\mathsf {T} }u_{k'}^{*}=\sum _{n=0}^{N-1}\left(e^{ {\frac {i2\pi }{N} }kn}\right)\left(e^{ {\frac {i2\pi }{N} }(-k')n}\right)=\sum _{n=0}^{N-1}e^{ {\frac {i2\pi }{N} }(k-k')n}=N~\delta _{kk'}$$}@} where {@{$\delta _{kk'}$ is the [Kronecker delta](Kronecker%20delta.md)}@}. (In the last step, {@{the summation is trivial if $k=k'$, where it is 1 + 1 + ⋯ = _N_}@}, and {@{otherwise is a [geometric series](geometric%20series.md) that can be explicitly summed to obtain zero}@}.) This orthogonality condition can be used to {@{derive the formula for the IDFT from the definition of the DFT}@}, and is {@{equivalent to the unitary property below}@}. <!--SR:!2027-12-08,904,316!2028-10-20,1192,356!2027-09-20,817,336!2029-10-10,1495,376!2027-08-02,846,356!2030-01-30,1584,376!2028-03-21,1026,356!2028-03-23,972,316-->

### The Plancherel theorem and Parseval's theorem

If {@{$X_{k}$ and $Y_{k}$ are the DFTs of $x_{n}$ and $y_{n}$ respectively}@} then {@{[Parseval's theorem](Parseval's%20theorem.md)}@} states: {@{$$\sum _{n=0}^{N-1}x_{n}y_{n}^{*}={\frac {1}{N} }\sum _{k=0}^{N-1}X_{k}Y_{k}^{*}$$}@} where the star denotes [complex conjugation](complex%20conjugate.md). {@{The [Plancherel theorem](Plancherel%20theorem.md)}@} is {@{a special case of Parseval's theorem}@} and states: {@{$$\sum _{n=0}^{N-1}|x_{n}|^{2}={\frac {1}{N} }\sum _{k=0}^{N-1}|X_{k}|^{2}$$}@}. <!--SR:!2028-06-30,1108,356!fsrs,2033-10-25T00:00:00.000Z,2524,2523.81677966,1,2,10,0,0,2026-11-27T00:00:00.000Z!fsrs,2032-01-05T00:00:00.000Z,2015,2014.83051435,1,2,10,0,0,2026-06-30T00:00:00.000Z!2029-01-30,1218,316!2027-07-31,842,356!2029-11-01,1515,376-->

These theorems are {@{also equivalent to the unitary condition below}@}. <!--SR:!2027-02-09,686,336-->

### periodicity

The periodicity can be {@{shown directly from the definition}@}: {@{$$X_{k+N}\ \triangleq \ \sum _{n=0}^{N-1}x_{n}e^{-{\frac {i2\pi }{N} }(k+N)n}=\sum _{n=0}^{N-1}x_{n}e^{-{\frac {i2\pi }{N} }kn}\underbrace {e^{-i2\pi n} } _{1}=\sum _{n=0}^{N-1}x_{n}e^{-{\frac {i2\pi }{N} }kn}=X_{k}$$}@}. <!--SR:!2028-08-19,1147,356!2029-12-15,1546,376-->

Similarly, it can be {@{shown that the IDFT formula leads to a periodic extension}@}. <!--SR:!2028-06-28,1106,356-->

### shift theorem

Multiplying {@{$x_{n}$ by a _linear phase_ $e^{ {\frac {i2\pi }{N} }nm}$ for some integer _m_}@} corresponds to {@{a _circular shift_ of the output $X_{k}$: $X_{k}$ is replaced by $X_{k-m}$ (shifted to the right, with warping, by _m_)}@}, where {@{the subscript is interpreted [modulo](modular%20arithmetic.md) _N_ (i.e., periodically)}@}. Similarly, {@{a circular shift of the input $x_{n}$ (e.g. shifted to the right, with warping, by _m_) corresponds to multiplying the output $X_{k}$ by a linear phase (with an opposite exponent sign, e.g. $e^{-\frac {i 2\pi} N km}$)}@}. Mathematically, if $\{x_{n}\}$ represents the vector __x__ then {@{$$\begin{aligned} {\mathcal {F} }(\{x_{n}\})_{k}=X_{k} & \implies {\mathcal {F} }\left(\left\{x_{n}\cdot e^{ {\frac {i2\pi }{N} }nm}\right\}\right)_{k}=X_{k-m} \\ \cdots & \implies {\mathcal {F} }\left(\left\{x_{n-m}\right\}\right)_{k}=X_{k}\cdot e^{-{\frac {i2\pi }{N} }km} \end{aligned}$$}@}. <!--SR:!fsrs,2031-10-16T00:00:00.000Z,1907,1907.13699858,1,2,10,0,0,2026-07-27T00:00:00.000Z!fsrs,2031-08-08T00:00:00.000Z,1732,1731.91257481,2.6807385,2,10,0,0,2026-11-10T00:00:00.000Z!2027-11-01,843,336!2027-10-12,823,296!2029-03-08,1228,316-->

> [!tip] tips
>
> - interpretation of the shift theorem ::@:: The Fourier shift theorem from the time domain to the frequency domain has an intuitive interpretation. Interpret the argument (angle) of the complex number for each frequency as its time offset. Shifting a signal to the right (with warping) in the time domain increases the time offset for all frequencies. This means the complex number for each frequency is multiplied (rotated) by $e^{-\frac {i 2\pi} N km}$, changing its argument (angle) while keeping its modulus (length) unchanged. This corresponds to shifting its corresponding complex sinusoid in the time domain to the right (with warping). <!--SR:!2027-09-02,802,307!fsrs,2032-12-01T00:00:00.000Z,2224,2224.002688,1,2,10,0,0,2026-10-30T00:00:00.000Z-->

### circular convolution theorem

- seee: [convolution theorem § functions of a discrete variable (sequences)](convolution%20theorem.md#functions%20of%20a%20discrete%20variable%20(sequences))

{@{The [convolution theorem](discrete-time%20Fourier%20transform.md#convolution) for the [discrete-time Fourier transform](discrete-time%20Fourier%20transform.md) \(DTFT\)}@} indicates that {@{a convolution of two sequences can be obtained as the inverse transform of the product of the individual transforms}@}. An important simplification occurs when {@{one of sequences is N-periodic, denoted here by $y_{_{N} }$}@}, because {@{$\scriptstyle {\text{DTFT} }\displaystyle \{y_{_{N} }\}$ is non-zero at only discrete frequencies \(see [DTFT § periodic data](discrete-time%20Fourier%20transform.md#periodic%20data)\)}@}, and therefore {@{so is its product with the continuous function $\scriptstyle {\text{DTFT} }\displaystyle \{x\}$}@}. That leads to {@{a considerable simplification of the inverse transform}@}: {@{$$x*y_{_{N} }\ =\ \scriptstyle {\rm {DTFT} }^{-1}\displaystyle \left[\scriptstyle {\rm {DTFT} }\displaystyle \{x\}\cdot \scriptstyle {\rm {DTFT} }\displaystyle \{y_{_{N} }\}\right]\ =\ \scriptstyle {\rm {DFT} }^{-1}\displaystyle \left[\scriptstyle {\rm {DFT} }\displaystyle \{x_{_{N} }\}\cdot \scriptstyle {\rm {DFT} }\displaystyle \{y_{_{N} }\}\right]$$}@}, where {@{$x_{_{N} }$ is a [periodic summation](periodic%20summation.md) of the $x$ sequence: $(x_{_{N} })_{n}\ \triangleq \sum _{m=-\infty }^{\infty }x_{(n-mN)}$}@}. <!--SR:!2029-01-26,1272,367!2031-01-26,1877,387!2031-09-16,2058,387!2028-02-24,873,307!2028-10-30,1193,367!2030-11-13,1697,327!2029-02-07,1270,367!2027-03-26,434,391-->

Customarily, the DFT and inverse DFT summations are taken {@{over the domain $[0, N - 1]$}@}. Defining those DFTs as $X$ and $Y$, the result is: {@{$$(x*y_{_{N} })_{n}\triangleq \sum _{\ell =-\infty }^{\infty }x_{\ell }\cdot (y_{_{N} })_{n-\ell }=\underbrace { {\mathcal {F} }^{-1} } _{\rm {DFT^{-1} } }\left\{X\cdot Y\right\}_{n}$$}@}. <!--SR:!2030-04-15,1650,387!fsrs,2031-03-18T00:00:00.000Z,1668,1668.30623612,2.13040023,2,10,0,0,2026-08-23T00:00:00.000Z-->

In practice, {@{the $x$ sequence is usually length _N_ or less}@}, and $y_{_{N} }$ is {@{a periodic extension of an N-length $y$-sequence, which can also be expressed as a _circular function_}@}: {@{$$(y_{_{N} })_{n}=\sum _{p=-\infty }^{\infty }y_{(n-pN)}=y_{(n\operatorname {mod} N)},\quad n\in \mathbb {Z}$$}@}. Then the convolution can be written as: {@{$${\mathcal {F} }^{-1}\left\{X\cdot Y\right\}_{n}=\sum _{\ell =0}^{N-1}x_{\ell }\cdot y_{_{(n-\ell )\operatorname {mod} N} } \triangleq (x*y_{_{N} })_{n}$$}@} which gives rise to the interpretation as {@{a _circular_ convolution of $x$ and $y$}@}. It is often used to {@{efficiently compute their linear convolution}@}. (see [circular convolution](circular%20convolution.md#example), {@{[fast convolution algorithms](convolution.md#fast%20convolution%20algorithms), and [overlap-save](overlap–save%20method.md)}@}) <!--SR:!2031-04-16,1942,387!fsrs,2031-01-29T00:00:00.000Z,1592,1592.15182641,1.85586587,2,10,0,0,2026-09-20T00:00:00.000Z!2028-12-21,1245,367!fsrs,2032-09-24T00:00:00.000Z,2176,2175.56049555,1,2,10,0,0,2026-10-10T00:00:00.000Z!2031-12-13,2135,387!2031-01-22,1876,387!fsrs,2032-02-05T00:00:00.000Z,2043,2043.32388987,1,2,10,0,0,2026-07-03T00:00:00.000Z-->

> [!tip] tips
>
> - intuition of the convolution theorem for [discrete-time Fourier transform](discrete-time%20Fourier%20transform.md) (DTFT) ::@:: The theorem says that the convolution of two signals in the time domain is the product of the two signals in the frequency domain. To understand this, imagine two signals decomposed into two linear combinations of complex sinusoids $e^{i 2\pi ft}$ with different frequencies $f$. Convolution of the two signals can also be expressed as the _sliding dot product_ of one signal and the other signal going backwards in time. That means the complex sinusoids are multiplied into terms like $A_0 A_1 \int_{\mathbb R} \! e^{i 2\pi f_0 \tau} e^{i 2\pi f_1 (t - \tau)} \,\mathrm{d}\tau$. Notice said terms can be rewritten as: $$\begin{aligned} A_0 A_1 \int_{\mathbb R} \! e^{i 2\pi f_0 \tau} e^{i 2\pi f_1 (t - \tau)} \,\mathrm{d}\tau & = A_0 A_1 e^{i 2\pi f_1 t} \int_{\mathbb R} \! e^{i 2\pi f_0 \tau} e^{-i 2\pi f_1 \tau} \,\mathrm{d}\tau \\ & = A_0 A_1 e^{i 2\pi f_1 t} \int_{\mathbb R} \! e^{i 2\pi f_0 \tau} \left(e^{i 2\pi f_1 \tau}\right)^* \,\mathrm{d}\tau \\ & = A_0 A_1 e^{i 2\pi f_1 t} \left\langle e^{i 2\pi f_0 \tau}, e^{i 2\pi f_1 \tau} \right\rangle && (\text{using the dot product that is linear in the 1st argument}) \end{aligned}$$. Intuitively (__not rigorous__, issues include infinite integration range, etc.), the dot product between two complex sinusoids of different frequencies ($f_0 \ne f_1$) cancels out while that of the same frequency ($f_0 = f_1$) has their amplitudes multiplied together ($A_0 A_1$; $e^{i 2\pi f_1 t}$ modifies the phase only). So the product of the two signals in the frequency domain is the DTFT of their convolution in the time domain. <!--SR:!2027-09-25,742,287!fsrs,2032-07-31T00:00:00.000Z,2134,2133.92247607,1,2,10,0,0,2026-09-27T00:00:00.000Z-->
> - intuition of the convolution theorem for discrete Fourier transform (DFT) ::@:: Discrete Fourier transform (DFT) makes (or requires) the signal in both the time and frequency domains discrete and periodic. The intuition for DFT is similar to that for DTFT. Simply repeat the chain of reasoning, but with periodic discrete signals in mind. Note that the above reasoning becomes mathematically rigorous for the DFT case. <!--SR:!2030-09-12,1770,387!2028-03-07,1020,367-->
> - reason why only one instead of both sequences is needed to be periodic to simplify DTFT operations into DFT operations ::@:: To simplify DTFT operations into DFT operations, both the time and frequency domain needs to be discrete and periodic. Both signals are already given to be discrete in the time domain, so their convolution is discrete, and the DTFT of their convolution is periodic. Now, consider that convolution at at particular input argument depends on the time shift (i.e. input argument) between the two signals. If one of the signal is periodic, then time shifting by a period (i.e. input argument is one period) is indistinguishable from zero time shifting (i.e. input argument is zero). So the resulting convolution is also periodic. This also means the convolution after DTFT is discrete. <!--SR:!fsrs,2031-02-23T00:00:00.000Z,1653,1652.93920821,2.13040023,2,10,0,0,2026-08-15T00:00:00.000Z!fsrs,2032-01-04T00:00:00.000Z,1994,1994.31461887,1,2,10,0,0,2026-07-20T00:00:00.000Z-->
> - reason why periodic summation preserves the convolution after windowing the summation ::@:: Consider convoluting two signals, with one being _P_-periodic. Convolution is performed over the entire input domain. We can split both signals into infinitely many _P_-length chunks. For the periodic signal, the chunks are all the same. Then the convolution of the two signals equals the sum of convolutions of a period of the _P_-periodic signal and each of the infinite _P_-length chunks of the other signal. By linearity, the latter equals to the convolution of a period of the _P_-periodic signal and the sum of the infinite _P_-length chunks. So we can sum up the infinite _P_-length chunks together and convert the infinite aperiodic signal into a _P_-length signal. Finally, after windowing the summation to _P_-length (instead of from negative infinity to positive infinity), the convolution is preserved. <!--SR:!fsrs,2033-11-20T00:00:00.000Z,2570,2569.84150777,1,2,10,0,0,2026-11-07T00:00:00.000Z!2029-08-26,1426,367-->

### cross-correlation theorem

Similar to above, by {@{applying the [circular convolution theorem](#ciruclar%20convolution%20theorem)}@}, {@{the [cross-correlation](cross-correlation.md) of $x$ and $y_{_{N} }$}@} is given by: {@{$$(x\star y_{_{N} })_{n}\triangleq \sum _{\ell =-\infty }^{\infty }x_{\ell }^{*}\cdot (y_{_{N} })_{n+\ell } = \sum_{\ell =-\infty }^{\infty} x_{-\ell }^{*} \cdot (y_{_N })_{n-\ell} = (x^*_{-n} * y_{_N })_n ={\mathcal {F} }^{-1}\left\{X^{*}\cdot Y\right\}_{n}$$}@}, considering that {@{the DFT of $\{x^*_{-n} \}$ is $X^*$ by [time and frequency reversal](#time%20and%20frequency%20reversal), and [conjugation in time](#conjugation%20in%20time)}@}. <!--SR:!2029-08-08,1345,327!fsrs,2032-02-13T00:00:00.000Z,2015,2015.33850355,1,2,10,0,0,2026-08-08T00:00:00.000Z!2027-01-14,608,327!fsrs,2033-06-02T00:00:00.000Z,2363,2362.61507553,1,2,10,0,0,2026-12-13T00:00:00.000Z-->

### uniqueness of the discrete Fourier transform

As seen above, the discrete Fourier transform has {@{the fundamental property of carrying convolution into componentwise product}@}. A natural question is {@{whether it is the only one with this ability}@}. It has been shown that {@{any linear transform that turns convolution into pointwise product is the DFT up to a permutation of coefficients}@}. Since {@{the number of permutations of n elements equals n!}@}, there exists {@{exactly n! linear and invertible maps with the same fundamental property as the DFT with respect to convolution}@}. <!--SR:!2029-03-31,1330,372!2032-01-12,2163,392!2028-12-03,1233,372!2027-04-05,740,352!2031-07-27,2023,392-->

### convolution theorem duality

It can also be shown that: $$\begin{aligned} \mathcal F\{\mathbf x \cdot \mathbf y \}_k & \triangleq \sum_{n = 0}^{N - 1} x_n \cdot y_n \cdot e^{-i\frac {2\pi} N kn} \\ & = \frac 1 N (\mathbf {X * Y_N})_k \,, \end{aligned}$$ which is {@{the circular convolution of $\mathbf X$ and $\mathbf Y$}@}. <!--SR:!2029-12-02,1428,332-->

By [expressing the inverse DFT in terms of the DFT](#expressing%20the%20inverse%20DFT%20in%20terms%20of%20the%20DFT), we can easily prove the above from the (forward) [convolution theorem](#circular%20convolution%20theorem): {@{$$\begin{aligned} \mathcal F^{-1}\{\mathbf {X * Y_N} \}_k & = \frac 1 N \mathcal F\{\mathbf {X^* * Y_N^*} \}_k^* \\ & = \frac 1 N \cdot \mathcal F\{\mathbf {X^*}\}_k^* \cdot \mathcal F\{\mathbf {Y_N^*}\}_k^* \\ & = \frac 1 N \cdot N \cdot \mathcal F^{-1}\{\mathbf {X}\}_k \cdot N \cdot \mathcal F^{-1}\{\mathbf {Y_N}\}_k \\ & = N \cdot \mathbf x_k \cdot \mathbf {y_{_N} }_k \\ \frac 1 N (\mathbf {X * Y_N})_k & = \mathcal F\{\mathbf x \cdot \mathbf {y_{_N} }\}_k \end{aligned}$$}@}. <!--SR:!2031-04-04,1804,332-->

### expressing the inverse DFT in terms of the DFT

A useful property of the DFT is that {@{the inverse DFT can be easily expressed in terms of the (forward) DFT, via several well-known "tricks"}@}. (For example, in {@{computations}@}, it is {@{often convenient to only implement a fast Fourier transform corresponding to one transform direction and then to get the other transform direction from the first}@}.) <!--SR:!2027-10-26,884,330!2029-05-28,1367,350!2028-04-20,971,330-->

First, we can compute the inverse DFT by {@{reversing all but one of the inputs (Duhamel _et al._, 1988)}@}: {@{$$\mathcal F^{-1}(\set{x_n}) = \frac 1 N \mathcal F(\set{x_{N - n} })$$}@}. (As usual, the subscripts are {@{interpreted [modulo](modular%20arithmetic.md) _N_; thus, for $n = 0$, we have $x_{N - 0} = x_0$}@}.) <!--SR:!2028-08-01,1133,350!2028-10-14,1112,310!2029-06-04,1370,350-->

Second, one can also {@{conjugate the inputs and outputs}@}: {@{$$\mathcal F^{-1}(\mathbf x) = \frac 1 N \mathcal F(\mathbf x^*)^*$$}@}. <!--SR:!fsrs,2032-06-13T00:00:00.000Z,2062,2061.762926,1,2,10,0,0,2026-10-21T00:00:00.000Z!2029-02-20,1290,350-->

Third, {@{a variant of this conjugation trick}@}, which is {@{sometimes preferable because it requires no modification of the data values}@}, involves {@{swapping real and imaginary parts (which can be done on a computer simply by modifying [pointers](pointer%20(computer%20programming).md))}@}. Define {@{$\operatorname {swap} (x_{n})$ as $x_{n}$ with its real and imaginary parts swapped—that is, if $x_{n}=a+bi$ then $\operatorname {swap} (x_{n})$ is $b+ai$}@}. Equivalently, {@{$\operatorname {swap} (x_{n})$ equals $ix_{n}^{*}$}@}. Then {@{$${\mathcal {F} }^{-1}(\mathbf {x} )={\frac {1}{N} }\operatorname {swap} ({\mathcal {F} }(\operatorname {swap} (\mathbf {x} )))$$}@}. That is, the inverse transform is {@{the same as the forward transform with the real and imaginary parts swapped for both input and output, up to a normalization (Duhamel _et al._, 1988)}@}. <!--SR:!2028-01-16,972,350!2029-05-31,1368,350!2027-06-09,790,330!fsrs,2031-08-21T00:00:00.000Z,1864,1863.92035088,1,2,10,0,0,2026-07-14T00:00:00.000Z!2028-10-01,1177,350!2027-11-30,910,330!2027-03-04,591,270-->

The conjugation trick can also be used to {@{define a new transform, closely related to the DFT, that is [involutory](involution%20(mathematics).md)—that is, which is its own inverse}@}. In particular, {@{$T(\mathbf {x} )={\mathcal {F} }\left(\mathbf {x} ^{*}\right)/{\sqrt {N} }$ is clearly its own inverse: $T(T(\mathbf {x} ))=\mathbf {x}$}@}. A closely related involutory transformation {@{(by a factor of $\frac {1+i}{\sqrt {2} }$) is $H(\mathbf {x} )={\mathcal {F} }\left((1+i)\mathbf {x} ^{*}\right)/{\sqrt {2N} }$}@}, since {@{the $(1+i)$ factors in $H(H(\mathbf {x} ))$ cancel the 2}@}. For {@{real inputs $\mathbf {x}$}@}, {@{the real part of $H(\mathbf {x} )$}@} is none other than {@{the [discrete Hartley transform](discrete%20Hartley%20transform.md), which is also involutory}@}. <!--SR:!2027-10-28,829,290!2029-10-03,1338,290!fsrs,2029-03-10T04:41:05.510Z,1009,1009.27172293,3.98153807,2,9,0,0,2026-06-05T04:41:05.510Z!2030-11-02,1703,330!2030-08-25,1644,310!2027-05-22,442,250!2027-12-15,637,412-->

### DFT of real and purely imaginary signals

If {@{$x_{0}, \ldots, x_{N-1}$ are [real numbers](real%20number.md), as they often are in practical applications}@}, then {@{the DFT $X_{0}, \ldots, X_{N-1}$ is [even conjugate symmetric](even%20and%20odd%20functions.md)}@}: {@{$$x_{n}\in \mathbb {R} \quad \forall n\in \{0, \ldots, N-1\}\implies X_{k}=X_{-k\mod N}^{*}\quad \forall k\in \{0, \ldots, N-1\}$$}@}, where {@{$X^{*}$ denotes [complex conjugation](complex%20conjugate.md)}@}. It follows that {@{for even $N$}@} {@{$X_{0}$ and $X_{N/2}$ are real-valued, and the remainder of the DFT is completely specified by just $N/2-1$ complex numbers}@}. Furthermore, if {@{$x_{0}, \ldots, x_{N - 1}$ is _additionally_ even, i.e. $x_{0} = x_{-k \mod N}$}@}, then {@{the DFT $X_{0}, \ldots, X_{N-1}$ is further constrained by $X_k = X_{-k \mod N}$ by [time and frequency reversal](#time%20and%20frequency%20reversal)}@}. Combined with the above property, {@{the DFT have no imaginary components for all frequencies}@}. <!--SR:!2031-02-18,1896,387!2027-10-28,892,347!2027-08-17,790,307!2031-04-13,1940,387!2031-12-25,2066,347!2031-07-21,2017,387!2031-06-15,1899,347!2030-06-15,1577,327!2029-08-10,1351,327-->

If {@{$x_{0}, \ldots, x_{N-1}$ are purely imaginary numbers}@}, then {@{the DFT $X_{0} ,\ldots, X_{N-1}$ is [odd conjugate symmetric](even%20and%20odd%20functions.md)}@}: {@{$$x_{n}\in i\mathbb {R} \quad \forall n\in \{0, \ldots, N-1\}\implies X_{k}=-X_{-k\mod N}^{*}\quad \forall k\in \{0, \ldots, N-1\}$$}@}, where {@{$X^{*}$ denotes [complex conjugation](complex%20conjugate.md)}@}. {@{Additional properties analogous to the previous paragraph}@} also apply. <!--SR:!2030-02-22,1503,347!2027-06-21,789,347!2028-01-12,943,347!2029-03-11,1312,367!2028-10-06,1183,367-->

## references

This text incorporates [content](https://en.wikipedia.org/wiki/discrete_Fourier_transform) from [Wikipedia](Wikipedia.md) available under the [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) license.

## further reading

- P. Duhamel; B. Piron; J. M. Etcheto (1988). "On computing the inverse DFT". _IEEE Transactions on Acoustics, Speech, and Signal Processing_. __36__ (2): 285–286. [doi](digital%20object%20identifier.md):[10.1109/29.1519](https://doi.org/10.1109%2F29.1519).
