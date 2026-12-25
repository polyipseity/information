---
aliases:
  - integration by substitution
tags:
  - flashcard/active/special/integration_by_substitution
  - language/in/English
---

# integration by substitution

## pitfalls

### _u_ not satisfying conditions

The substituting $u$ {@{should be [differentiable](../general/differentiable%20function.md) and $u'$ should be [integrable](../general/integral.md)}@}. An example is {@{substituting $u = \frac 1 x$ into $\int_{-1}^1 \! \mathrm{d}x$}@}: <!--SR:!fsrs,2032-10-23T00:00:00.000Z,2267,2266.83932309,1,2,10,0,0,2026-08-09T00:00:00.000Z!2030-03-19,1617,330-->

$$
\begin{aligned}
& \phantom{=} \int_{-1}^1 \! \mathrm{d}x \\
(\text{error}) & = -\int_{-1}^1 \! x^2 \,\mathrm{d}u && \left( \mathrm{d}u = -\frac 1 {x^2} \,\mathrm{d}x \right) \\
& = \int_1^{-1} \frac 1 {u^2} \,\mathrm{d}u \\
& = \left[ \frac 1 u \right]_1^{-1} \\
& = -1 - 1 \\
& = -2
\end{aligned}
$$

But the integral value is obviously 2, not -2. This is because {@{$u$ is not even defined at $x = 0$}@}. <!--SR:!2032-08-05,2286,330-->

### integrand is non-rewritable

The integrand {@{must be rewritable in terms of $u$ within the bounds of integration}@}. An example is {@{substituting $u = x^2$ into $\int_{-1}^1 \! x^2 \,\mathrm{d}x$}@}: <!--SR:!fsrs,2034-10-24T00:00:00.000Z,2861,2861.47825084,1,2,11,0,0,2026-12-24T00:00:00.000Z!fsrs,2032-05-04T00:00:00.000Z,1956,1955.53437366,2.98092302,2,10,0,0,2026-12-26T00:00:00.000Z-->

$$
\begin{aligned}
& \phantom{=} \int_{-1}^1 \! x^2 \,\mathrm{d}x \\
& = \frac 1 2 \int_1^1 \! x \,\mathrm{d}u && \left( \mathrm{d}u = 2x \,\mathrm{d}x \right) \\
(\text{error}) & = \frac 1 2 \int_1^1 \! \sqrt u \,\mathrm{d}u \\
& = \left[\frac 2 3 u^{\frac 3 2} \right]_1^1 \\
& = 0
\end{aligned}
$$

But the integral value is obviously $\frac 2 3$, not 0. This is because {@{$x \ne \sqrt u$ when $x$ is negative, and the bounds of integration $[-1, 1]$ contain negative $x$}@}. Furthermore, {@{this substitution would have worked if the bounds of integration were $[0, 1]$ instead of $[-1, 1]$, as $x$ is never negative in this case}@}. Alternatively, splitting {@{the integral into two integrals on $[-1, 0]$ and $[0, 1]$ respectively}@}, then using {@{$x = -\sqrt u$ instead of $x = \sqrt u$ for the integral with negative bounds of integration}@}, would also have worked. <!--SR:!2029-08-21,1416,310!2032-01-22,2149,330!fsrs,2030-10-27T05:24:22.107Z,1604,1604.14731591,2.98092302,2,10,0,0,2026-06-06T05:24:22.107Z!fsrs,2028-01-14T00:00:00.000Z,469,468.69043243,1,2,3,0,0,2026-10-02T00:00:00.000Z-->
