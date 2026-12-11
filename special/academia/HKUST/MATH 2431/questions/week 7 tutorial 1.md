---
aliases:
    - HKUST MATH 2431 week 7 tutorial 1
    - HKUST MATH2431 week 7 tutorial 1
    - MATH 2431 week 7 tutorial 1
    - MATH2431 week 7 tutorial 1
tags:
    - flashcard/active/special/academia/HKUST/MATH_2431/questions/week_7_tutorial_1
    - language/in/English
---

# week 7 tutorial 1

- HKUST MATH 2431

The questions on this page summarize the _official tutorial materials_ for week 7. Because they come from course materials rather than repository-authored review prompts, each question is kept as a markdown quote block and the clozes live inside that quoted Q&A block.

- topics: measurable functions; random variables; laws of random variables; measurable transformations.

> Prove the half-line criterion: $X\colon\Omega\to\mathbb{R}$ is a random variable iff $\{X\le x\}\in\mathcal{F}$ for every $x\in\mathbb{R}$, and extend the statement to any generating family $\mathcal{E}$ with $\sigma(\mathcal{E})=\mathcal{B}(\mathbb{R})$.
>
> ---
>
> - solution: {@{the half-line criterion holds, and any generating family suffices}@}
> - explanation: We prove {@{the two directions separately}@}. Forward direction: {@{if $X$ is already a random variable, then by definition $X^{-1}(B)\in\mathcal F$ for every Borel set $B$}@}. In particular, since $(-\infty,x]$ is Borel, {@{we have $\{X\le x\}=X^{-1}(( -\infty,x])\in\mathcal F$}@}. Reverse direction: {@{assume that $\{X\le x\}\in\mathcal F$ for every $x\in\mathbb R$}@}. Define {@{the class $\mathcal G:=\{A\subseteq\mathbb R:X^{-1}(A)\in\mathcal F\}$}@}. Then {@{this class $\mathcal G$ is a sigma-algebra on $\mathbb R$ because preimages preserve complements and countable unions}@}. By assumption {@{every left half-line belongs to $\mathcal G$}@}, and since left half-lines {@{generate $\mathcal B(\mathbb R)$}@}, we obtain {@{the inclusion $\mathcal B(\mathbb R)\subseteq\mathcal G$}@}. Therefore $X^{-1}(B)\in\mathcal F$ for every Borel set $B$, so {@{$X$ is a random variable}@}. More generally, if $\mathcal E$ satisfies {@{the condition $\sigma(\mathcal E)=\mathcal B(\mathbb R)$}@} and $X^{-1}(E)\in\mathcal F$ for every $E\in\mathcal E$, then the same argument shows that it is enough to check preimages of {@{any generating family of the Borel sigma-algebra}@}. <!--SR:!fsrs,2027-04-30T00:00:00.000Z,291,291.42724554,1,2,7,0,0,2026-07-13T00:00:00.000Z!fsrs,2027-06-03T00:00:00.000Z,317,317.09832588,1,2,7,0,0,2026-07-21T00:00:00.000Z!fsrs,2027-04-14T00:00:00.000Z,278,278.46760619,1,2,7,0,0,2026-07-10T00:00:00.000Z!fsrs,2027-04-25T00:00:00.000Z,287,287.11697064,1,2,7,0,0,2026-07-12T00:00:00.000Z!fsrs,2027-04-20T00:00:00.000Z,283,282.79716409,1,2,7,0,0,2026-07-11T00:00:00.000Z!fsrs,2027-05-07T00:00:00.000Z,296,295.72812302,1,2,7,0,0,2026-07-15T00:00:00.000Z!fsrs,2027-04-30T00:00:00.000Z,291,291.42724554,1,2,7,0,0,2026-07-13T00:00:00.000Z!fsrs,2027-05-07T00:00:00.000Z,296,295.72812302,1,2,7,0,0,2026-07-15T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

<!-- markdownlint MD028 -->

> Verify that the law $P_X[A]=P[X\in A]$ of an $(S,\mathcal{S})$-valued random variable is a probability measure on $(S,\mathcal{S})$.
>
> ---
>
> - solution: {@{$P_X$ is a probability measure on $(S,\mathcal S)$}@}
> - explanation: Check the measure axioms directly: {@{non-negativity is inherited from $P$}@}, normalization is {@{the identity $P_X(S)=P(X\in S)=P(\Omega)=1$}@}, and for {@{pairwise disjoint sets}@} $(A_i)\subseteq\mathcal S$ we have {@{the preimages $X^{-1}(A_i)$ pairwise disjoint in $\mathcal F$}@}, so {@{countable additivity becomes $P_X(\bigcup_iA_i)=P(\bigcup_iX^{-1}(A_i))=\sum_iP(X^{-1}(A_i))=\sum_iP_X(A_i)$}@}. Therefore {@{$P_X$ is a probability measure}@}. <!--SR:!fsrs,2027-04-25T00:00:00.000Z,287,287.11697064,1,2,7,0,0,2026-07-12T00:00:00.000Z!fsrs,2027-06-19T00:00:00.000Z,330,329.81882824,1,2,7,0,0,2026-07-24T00:00:00.000Z!fsrs,2027-04-30T00:00:00.000Z,291,291.42724554,1,2,7,0,0,2026-07-13T00:00:00.000Z!fsrs,2027-04-20T00:00:00.000Z,283,282.79716409,1,2,7,0,0,2026-07-11T00:00:00.000Z!fsrs,2027-04-20T00:00:00.000Z,283,282.79716409,1,2,7,0,0,2026-07-11T00:00:00.000Z!fsrs,2027-05-07T00:00:00.000Z,296,295.72812302,1,2,7,0,0,2026-07-15T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

<!-- markdownlint MD028 -->

> If $f\colon(\Omega,\mathcal{F})\to(G,\mathcal{G})$ and $g\colon(G,\mathcal{G})\to(H,\mathcal{H})$ are measurable, prove that $g\circ f$ is measurable.
>
> ---
>
> - solution: {@{the composition $g\circ f$ is measurable}@}
> - explanation: {@{For arbitrary $A\in\mathcal H$, measurability of $g$ gives the first preimage condition $g^{-1}(A)\in\mathcal G$}@}, and then {@{measurability of $f$ gives the second preimage condition $f^{-1}(g^{-1}(A))\in\mathcal F$}@}. {@{Using the identity $(g\circ f)^{-1}(A)=f^{-1}(g^{-1}(A))$}@}, every measurable target set has measurable preimage under $g\circ f$, so {@{$g\circ f$ is measurable}@}. This is exactly why measurability is {@{closed under composition}@}. <!--SR:!fsrs,2027-04-09T00:00:00.000Z,274,274.1280869,1,2,7,0,0,2026-07-09T00:00:00.000Z!fsrs,2027-06-08T00:00:00.000Z,321,321.346657,1,2,7,0,0,2026-07-22T00:00:00.000Z!fsrs,2027-04-09T00:00:00.000Z,274,274.1280869,1,2,7,0,0,2026-07-09T00:00:00.000Z!fsrs,2027-04-09T00:00:00.000Z,274,274.1280869,1,2,7,0,0,2026-07-09T00:00:00.000Z!fsrs,2027-05-01T00:00:00.000Z,291,291.42724554,1,2,7,0,0,2026-07-14T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

<!-- markdownlint MD028 -->

> Light-intensity model: if $\theta\sim\mathrm{U}(( -\pi/2,\pi/2))$ and $X=a\tan\theta$, show that $X$ has density $\dfrac{a}{\pi(a^2+x^2)}$.
>
> ---
>
> - solution: {@{$X$ has density $\dfrac{a}{\pi(a^2+x^2)}$ on $\mathbb R$}@}
> - explanation: Since $x=a\tan\theta$ is {@{strictly increasing on $( -\pi/2,\pi/2)$}@}, {@{the CDF method}@} gives {@{the formula $F_X(x)=P(X\le x)=P(\theta\le\arctan(x/a))=(\arctan(x/a)+\pi/2)/\pi$}@}, and hence {@{the density $f_X(x)=\frac{a}{\pi(a^2+x^2)}$}@}. Equivalently, one can use {@{the inverse-derivative formula}@} with inverse {@{the inverse map $\theta(x)=\arctan(x/a)$ and derivative $\left|d\theta/dx\right|=a/(a^2+x^2)$}@}. <!--SR:!fsrs,2027-05-07T00:00:00.000Z,296,295.72812302,1,2,7,0,0,2026-07-15T00:00:00.000Z!fsrs,2027-05-01T00:00:00.000Z,291,291.42724554,1,2,7,0,0,2026-07-14T00:00:00.000Z!fsrs,2027-05-01T00:00:00.000Z,291,291.42724554,1,2,7,0,0,2026-07-14T00:00:00.000Z!fsrs,2027-04-14T00:00:00.000Z,278,278.46760619,1,2,7,0,0,2026-07-10T00:00:00.000Z!fsrs,2027-06-03T00:00:00.000Z,317,317.09832588,1,2,7,0,0,2026-07-21T00:00:00.000Z!fsrs,2027-05-29T00:00:00.000Z,313,312.84164192,1,2,7,0,0,2026-07-20T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

<!-- markdownlint MD028 -->

> Let $\Omega=\{1,2,3,4,5,6\}$, $\mathcal{F}=\{\varnothing,\Omega,\{1,2\},\{3,4,5,6\}\}$, and $P(\{1,2\})=p$. Define $X(\omega)=1$ for $\omega=1,2$ and $X(\omega)=-1$ otherwise; define $Y(\omega)=1$ for $\omega=1,2,3$ and $Y(\omega)=0$ otherwise. Decide whether $X$ and $Y$ are random variables, and find the distribution function when it exists.
>
> ---
>
> - solution: {@{$X$ is measurable with CDF $F_X(x)=0$ for $x<-1$, $F_X(x)=1-p$ for $-1\le x<1$, and $F_X(x)=1$ for $x\ge1$, while $Y$ is not measurable}@}
> - explanation: {@{For $X$, the relevant preimages are $X^{-1}(\{1\})=\{1,2\}$ and $X^{-1}(\{-1\})=\{3,4,5,6\}$, both in $\mathcal F$}@}, so {@{$X$ is measurable}@}. {@{Its law is therefore given by $P(X=1)=p$ and $P(X=-1)=1-p$}@}, which yields {@{the cumulative distribution function $F_X(x)=0$ for $x<-1$, $F_X(x)=1-p$ for $-1\le x<1$, and $F_X(x)=1$ for $x\ge1$}@}. {@{For $Y$, the preimage $Y^{-1}(\{1\})=\{1,2,3\}$ is not in $\mathcal F$}@}, so {@{$Y$ is not measurable}@}. <!--SR:!fsrs,2027-04-14T00:00:00.000Z,278,278.46760619,1,2,7,0,0,2026-07-10T00:00:00.000Z!fsrs,2027-06-14T00:00:00.000Z,326,325.58679272,1,2,7,0,0,2026-07-23T00:00:00.000Z!fsrs,2027-05-07T00:00:00.000Z,296,295.72812302,1,2,7,0,0,2026-07-15T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

<!-- markdownlint MD028 -->

> If $(X_j)_{j\ge 1}$ is a sequence of random variables, show that $\inf_j X_j$ and $\sup_j X_j$ are random variables.
>
> ---
>
> - solution: {@{$\inf_j X_j$ and $\sup_j X_j$ are both random variables}@}
> - explanation: By {@{the half-line criterion}@}, it is enough to show that {@{events of the form $\{Y\le x\}$ are measurable}@}. For $Y=\sup_jX_j$ we {@{handle directly: $\{\sup_jX_j\le x\}=\bigcap_{j\ge1}\{X_j\le x\}$}@}, because the supremum is {@{at most $x$ iff every $X_j$ is at most $x$}@}. Countable intersections {@{preserve measurability, so $\sup_jX_j$ is a random variable}@}.
>
> For $\inf_jX_j$, use {@{duality: $\inf_jX_j = -\sup_j(-X_j)$}@}. Since each $X_j$ is {@{a random variable}@}, so is {@{$-X_j$ (negation is continuous, hence Borel measurable)}@}. By the previous paragraph {@{$\sup_j(-X_j)$ is a random variable}@}, and applying {@{negation again preserves measurability}@}. Hence {@{$\inf_jX_j$ is a random variable}@}.
>
> ({@{A direct formula}@} is also possible: {@{$\{\inf_jX_j\le x\}=\bigcap_{k\ge1}\bigcup_{j\ge1}\{X_j\le x+1/k\}$}@}, writing {@{$(-\infty,x]$ as a $G_\delta$ set}@}. {@{The $\bigcap_k$ supplies the $\varepsilon$ margin that a naive $\bigcup_j\{X_j\le x\}$ would miss}@} — {@{a common pitfall illustrated by $X_j=x+1/j$}@}, where {@{the naive union is empty yet the infimum equals $x$}@}.) <!--SR:!fsrs,2027-11-06T00:00:00.000Z,397,396.77501923,1,2,3,0,0,2026-10-05T00:00:00.000Z!fsrs,2027-11-06T00:00:00.000Z,397,396.77501923,1,2,3,0,0,2026-10-05T00:00:00.000Z!fsrs,2027-11-06T00:00:00.000Z,397,396.77501923,1,2,3,0,0,2026-10-05T00:00:00.000Z!fsrs,2027-11-06T00:00:00.000Z,397,396.77501923,1,2,3,0,0,2026-10-05T00:00:00.000Z!fsrs,2027-11-06T00:00:00.000Z,397,396.77501923,1,2,3,0,0,2026-10-05T00:00:00.000Z!fsrs,2027-11-06T00:00:00.000Z,397,396.77501923,1,2,3,0,0,2026-10-05T00:00:00.000Z!fsrs,2027-11-06T00:00:00.000Z,397,396.77501923,1,2,3,0,0,2026-10-05T00:00:00.000Z!fsrs,2027-11-06T00:00:00.000Z,397,396.77501923,1,2,3,0,0,2026-10-05T00:00:00.000Z!fsrs,2027-11-06T00:00:00.000Z,397,396.77501923,1,2,3,0,0,2026-10-05T00:00:00.000Z!fsrs,2027-11-06T00:00:00.000Z,397,396.77501923,1,2,3,0,0,2026-10-05T00:00:00.000Z!fsrs,2027-11-06T00:00:00.000Z,397,396.77501923,1,2,3,0,0,2026-10-05T00:00:00.000Z!fsrs,2027-11-06T00:00:00.000Z,397,396.77501923,1,2,3,0,0,2026-10-05T00:00:00.000Z!fsrs,2027-11-06T00:00:00.000Z,397,396.77501923,1,2,3,0,0,2026-10-05T00:00:00.000Z!fsrs,2027-11-06T00:00:00.000Z,397,396.77501923,1,2,3,0,0,2026-10-05T00:00:00.000Z!fsrs,2027-11-06T00:00:00.000Z,397,396.77501923,1,2,3,0,0,2026-10-05T00:00:00.000Z!fsrs,2027-11-06T00:00:00.000Z,397,396.77501923,1,2,3,0,0,2026-10-05T00:00:00.000Z!fsrs,2027-11-06T00:00:00.000Z,397,396.77501923,1,2,3,0,0,2026-10-05T00:00:00.000Z!fsrs,2027-11-06T00:00:00.000Z,397,396.77501923,1,2,3,0,0,2026-10-05T00:00:00.000Z-->
