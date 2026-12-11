---
aliases:
    - HKUST MATH 2431 week 2 tutorial 1
    - HKUST MATH2431 week 2 tutorial 1
    - MATH 2431 week 2 tutorial 1
    - MATH2431 week 2 tutorial 1
tags:
    - flashcard/active/special/academia/HKUST/MATH_2431/questions/week_2_tutorial_1
    - language/in/English
---

# week 2 tutorial 1

- HKUST MATH 2431

The questions on this page summarize the _official tutorial materials_ for week 2. Because they come from course materials rather than repository-authored review prompts, each question is kept as a markdown quote block and the clozes live inside that quoted Q&A block.

- topics: elementary combinatorics; sample spaces; events; sigma-algebras.

> Find the number of non-negative integer solutions of $x_1+\cdots+x_n=r$.
>
> ---
>
> - solution: {@{$\binom{n+r-1}{r}=\binom{n+r-1}{n-1}$ non-negative integer solutions}@}
> - explanation: Use {@{stars-and-bars}@}: model each solution as {@{$r$ stars}@} and {@{$n-1$ separators}@}, note {@{the bijection between arrangements and non-negative integer tuples}@}, then count arrangements by choosing separator (or star) positions among {@{$n+r-1$ slots}@}, giving {@{the count $\binom{n+r-1}{r}=\binom{n+r-1}{n-1}$}@}. Thus {@{counting solutions is equivalent to counting slot arrangements of stars and bars}@}. <!--SR:!fsrs,2027-06-09T00:00:00.000Z,309,308.57643926,1,2,7,0,0,2026-08-04T00:00:00.000Z!fsrs,2027-06-09T00:00:00.000Z,309,308.57643926,1,2,7,0,0,2026-08-04T00:00:00.000Z!fsrs,2027-07-05T00:00:00.000Z,330,329.81882824,1,2,7,0,0,2026-08-09T00:00:00.000Z!fsrs,2027-06-03T00:00:00.000Z,304,304.30256839,1,2,7,0,0,2026-08-03T00:00:00.000Z!fsrs,2027-06-03T00:00:00.000Z,304,304.30256839,1,2,7,0,0,2026-08-03T00:00:00.000Z!fsrs,2027-06-24T00:00:00.000Z,321,321.346657,1,2,7,0,0,2026-08-07T00:00:00.000Z!fsrs,2027-05-13T00:00:00.000Z,287,287.11697064,1,2,7,0,0,2026-07-30T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

<!-- markdownlint MD028 -->

> Expand $(x_1+x_2+x_3)^5$.
>
> ---
>
> - solution: {@{$(x_1+x_2+x_3)^5=\sum_{i+j+k=5}\binom{5}{i,j,k}x_1^ix_2^jx_3^k$}@}
> - explanation: Apply {@{the multinomial theorem}@}: collect terms by {@{exponent triple $(i,j,k)$}@} with {@{$i,j,k\ge 0$ and $i+j+k=5$}@}, use {@{the coefficient $\binom{5}{i,j,k}=\frac{5!}{i!j!k!}$}@} from {@{counting permutations of repeated factors}@}, and obtain {@{the expansion $(x_1+x_2+x_3)^5=\sum_{i+j+k=5}\binom{5}{i,j,k}x_1^ix_2^jx_3^k$}@}. The key memory aid is that {@{the exponents record how often each variable is chosen among the 5 factors}@}. <!--SR:!fsrs,2027-06-30T00:00:00.000Z,326,325.58679272,1,2,7,0,0,2026-08-08T00:00:00.000Z!fsrs,2027-07-05T00:00:00.000Z,330,329.81882824,1,2,7,0,0,2026-08-09T00:00:00.000Z!fsrs,2027-06-03T00:00:00.000Z,304,304.30256839,1,2,7,0,0,2026-08-03T00:00:00.000Z!fsrs,2027-07-05T00:00:00.000Z,330,329.81882824,1,2,7,0,0,2026-08-09T00:00:00.000Z!fsrs,2027-05-24T00:00:00.000Z,296,295.72812302,1,2,7,0,0,2026-08-01T00:00:00.000Z!fsrs,2027-06-24T00:00:00.000Z,321,321.346657,1,2,7,0,0,2026-08-07T00:00:00.000Z!fsrs,2027-05-13T00:00:00.000Z,287,287.11697064,1,2,7,0,0,2026-07-30T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

<!-- markdownlint MD028 -->

> Find the number of arrangements of "MIIIISSSSPP".
>
> ---
>
> - solution: {@{$\dfrac{11!}{4!4!2!}=\binom{11}{1,4,4,2}$ arrangements}@}
> - explanation: Treat the word as {@{a multiset permutation problem}@} with {@{$11$ total symbols}@} and repeated counts {@{of $1,4,4,2$}@}. You can count it by {@{direct multinomial reasoning}@}: choose which {@{position is the unique $M$}@}, then choose which {@{$4$ of the remaining 10 positions are $I$}@}, which {@{$4$ positions of what remains are $S$}@}, and {@{the rest are $P$}@}; equivalently, divide $11!$ by {@{factorials of repeated groups}@} to remove overcounting, yielding {@{the count $\dfrac{11!}{4!4!2!}=\binom{11}{1,4,4,2}$}@}. <!--SR:!fsrs,2027-06-14T00:00:00.000Z,313,312.84164192,1,2,7,0,0,2026-08-05T00:00:00.000Z!fsrs,2027-07-05T00:00:00.000Z,330,329.81882824,1,2,7,0,0,2026-08-09T00:00:00.000Z!fsrs,2027-05-18T00:00:00.000Z,291,291.42724554,1,2,7,0,0,2026-07-31T00:00:00.000Z!fsrs,2027-04-27T00:00:00.000Z,287,287.11697064,1,2,7,0,0,2026-07-14T00:00:00.000Z!fsrs,2027-04-22T00:00:00.000Z,283,282.79716409,1,2,7,0,0,2026-07-13T00:00:00.000Z!fsrs,2027-04-11T00:00:00.000Z,274,274.1280869,1,2,7,0,0,2026-07-11T00:00:00.000Z!fsrs,2027-06-30T00:00:00.000Z,326,325.58679272,1,2,7,0,0,2026-08-08T00:00:00.000Z!fsrs,2027-07-05T00:00:00.000Z,330,329.81882824,1,2,7,0,0,2026-08-09T00:00:00.000Z!fsrs,2027-06-30T00:00:00.000Z,326,325.58679272,1,2,7,0,0,2026-08-08T00:00:00.000Z!fsrs,2027-07-05T00:00:00.000Z,330,329.81882824,1,2,7,0,0,2026-08-09T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

<!-- markdownlint MD028 -->

> In an archer session, each round has three arrows and the session ends when one round hits the target three times. Build a sample space and identify $\bigcap_{n=1}^{\infty}A_n$, where $A_n$ is the event that the session lasts longer than $n$ rounds.
>
> ---
>
> - solution: {@{$\bigcap_{n=1}^{\infty}A_n=\{\text{no round is ever "SSS"}\}$, so the session never terminates}@}
> - explanation: Model each arrow by {@{a set $\{S,F\}$}@}, each round by {@{the cube $\{S,F\}^3$}@}, and the whole experiment by {@{the product $(\{S,F\}^3)^{\mathbb{N}}$}@} with {@{stopping at first "SSS"}@}; this space contains {@{some extra infinite paths}@}, but that is {@{fine because it still describes every possible round-by-round history}@} and the stopping rule simply {@{ignores the probability-zero extra ones}@}. Since {@{$A_n$ means duration exceeds $n$ rounds}@}, the intersection over all $n$ is exactly {@{the infinite-duration event $\bigcap_{n=1}^{\infty}A_n=\{\text{no round is ever "SSS"}\}$}@}, i.e. the session {@{never terminates}@}. <!--SR:!fsrs,2027-06-03T00:00:00.000Z,304,304.30256839,1,2,7,0,0,2026-08-03T00:00:00.000Z!fsrs,2027-07-05T00:00:00.000Z,330,329.81882824,1,2,7,0,0,2026-08-09T00:00:00.000Z!fsrs,2027-06-19T00:00:00.000Z,317,317.09832588,1,2,7,0,0,2026-08-06T00:00:00.000Z!fsrs,2027-05-02T00:00:00.000Z,291,291.42724554,1,2,7,0,0,2026-07-15T00:00:00.000Z!fsrs,2027-07-05T00:00:00.000Z,330,329.81882824,1,2,7,0,0,2026-08-09T00:00:00.000Z!fsrs,2027-05-02T00:00:00.000Z,291,291.42724554,1,2,7,0,0,2026-07-15T00:00:00.000Z!fsrs,2027-06-09T00:00:00.000Z,309,308.57643926,1,2,7,0,0,2026-08-04T00:00:00.000Z!fsrs,2027-06-30T00:00:00.000Z,326,325.58679272,1,2,7,0,0,2026-08-08T00:00:00.000Z!fsrs,2027-06-19T00:00:00.000Z,317,317.09832588,1,2,7,0,0,2026-08-06T00:00:00.000Z!fsrs,2027-05-24T00:00:00.000Z,296,295.72812302,1,2,7,0,0,2026-08-01T00:00:00.000Z!fsrs,2027-05-24T00:00:00.000Z,296,295.72812302,1,2,7,0,0,2026-08-01T00:00:00.000Z-->

<!-- markdownlint MD028 -->

> In the repeating coin-flip game where A, B, C flip in order and the first head wins, describe the events "A wins", "B wins", and the complement $(A\cup B)^c$ using the sample space $S=\{1,01,001,0001,\ldots,000\cdots\}$.
>
> ---
>
> - solution: {@{$A=\{x\in S:\operatorname{len}(x)\equiv1\pmod3\}$ and $B=\{x\in S:\operatorname{len}(x)\equiv2\pmod3\}$, with $(A\cup B)^c$ the 'C wins' and no-winner outcomes}@}
> - explanation: {@{Encode outcomes by the index of first head, or the infinite all-tail sequence}@}, and {@{the winner is determined by the residue $\ell\bmod 3$}@}, so {@{the events are $A=\{x\in S:\operatorname{len}(x)\equiv1\pmod3\}$ and $B=\{x\in S:\operatorname{len}(x)\equiv2\pmod3\}$}@}; importantly, the process space includes {@{infinite sequences}@} as legitimate outcomes, so if no head ever appears that path is still an outcome, hence {@{the complement $(A\cup B)^c$}@} is {@{'C wins' together with the no-winner infinite-tail outcome}@}. <!--SR:!fsrs,2027-06-30T00:00:00.000Z,326,325.58679272,1,2,7,0,0,2026-08-08T00:00:00.000Z!fsrs,2027-05-02T00:00:00.000Z,291,291.42724554,1,2,7,0,0,2026-07-15T00:00:00.000Z!fsrs,2027-07-05T00:00:00.000Z,330,329.81882824,1,2,7,0,0,2026-08-09T00:00:00.000Z!fsrs,2027-05-02T00:00:00.000Z,291,291.42724554,1,2,7,0,0,2026-07-15T00:00:00.000Z!fsrs,2027-05-24T00:00:00.000Z,296,295.72812302,1,2,7,0,0,2026-08-01T00:00:00.000Z!fsrs,2027-07-05T00:00:00.000Z,330,329.81882824,1,2,7,0,0,2026-08-09T00:00:00.000Z!fsrs,2027-07-05T00:00:00.000Z,330,329.81882824,1,2,7,0,0,2026-08-09T00:00:00.000Z-->

<!-- markdownlint MD028 -->

> Five people $A,B,C,D,E$ are arranged in a line and then in a circle. How many arrangements are possible in each case?
>
> ---
>
> - solution: {@{$5!=120$ in a line and $(5-1)!=4!=24$ in a circle}@}
> - explanation: {@{For a line, use all permutations of 5 distinct people}@}, giving {@{the count $5!=120$}@}; {@{for a circle, identify rotations as equivalent}@}, {@{fix one anchor person}@} to quotient rotations, and {@{count the remaining arrangements as $(5-1)!=4!=24$}@}. <!--SR:!fsrs,2027-06-09T00:00:00.000Z,309,308.57643926,1,2,7,0,0,2026-08-04T00:00:00.000Z!fsrs,2027-05-18T00:00:00.000Z,291,291.42724554,1,2,7,0,0,2026-07-31T00:00:00.000Z!fsrs,2027-07-05T00:00:00.000Z,330,329.81882824,1,2,7,0,0,2026-08-09T00:00:00.000Z!fsrs,2027-05-18T00:00:00.000Z,291,291.42724554,1,2,7,0,0,2026-07-31T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

<!-- markdownlint MD028 -->

> A committee of 5 is chosen from 6 men and 4 women, with no restriction. Count the committees.
>
> ---
>
> - solution: {@{$\binom{10}{5}=252$}@} <!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

<!-- markdownlint MD028 -->

> One particular person must be included in a committee of 5 chosen from 6 men and 4 women. Count the committees.
>
> ---
>
> - solution: {@{$\binom{9}{4}=126$}@}
> - explanation: {@{Include the designated person first, then choose 4 of the remaining 9, giving $\binom{9}{4}=126$.}@} <!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

<!-- markdownlint MD028 -->

> A committee of 5 chosen from 6 men and 4 women must have 3 men and 2 women. Count the committees.
>
> ---
>
> - solution: {@{$\binom{6}{3}\binom{4}{2}=120$}@}
> - explanation: {@{Exactly 3 men and 2 women gives $\binom{6}{3}\binom{4}{2}=120$.}@} <!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

<!-- markdownlint MD028 -->

> A committee of 5 chosen from 6 men and 4 women must have a majority of women. Count the committees.
>
> ---
>
> - solution: {@{$\binom{4}{3}\binom{6}{2}+\binom{4}{4}\binom{6}{1}=60+6=66$}@}
> - explanation: {@{Majority women means either 3W2M or 4W1M, so the total is $\binom{4}{3}\binom{6}{2}+\binom{4}{4}\binom{6}{1}=60+6=66$.}@} <!--SR:!fsrs,2027-05-02T00:00:00.000Z,291,291.42724554,1,2,7,0,0,2026-07-15T00:00:00.000Z!fsrs,2027-05-24T00:00:00.000Z,296,295.72812302,1,2,7,0,0,2026-08-01T00:00:00.000Z-->

<!-- markdownlint MD028 -->

> Ten Oreo pieces are sprinkled onto 3 distinguishable scoops of ice cream. How many distributions are possible?
>
> ---
>
> - solution: {@{$\binom{10+3-1}{3-1}=\binom{12}{2}=66$ distributions}@}
> - explanation: {@{Let $u_i$ denote}@} {@{pieces on scoop $i$}@} so the constraint is {@{$u_1+u_2+u_3=10$ with $u_i\ge0$}@}; {@{apply stars-and-bars}@} using {@{$10$ stars and $2$ bars}@} {@{to count non-negative solutions, obtaining the count $\binom{10+3-1}{3-1}=\binom{12}{2}=66$}@}. <!--SR:!fsrs,2027-05-02T00:00:00.000Z,291,291.42724554,1,2,7,0,0,2026-07-15T00:00:00.000Z!fsrs,2027-06-19T00:00:00.000Z,317,317.09832588,1,2,7,0,0,2026-08-06T00:00:00.000Z!fsrs,2027-06-19T00:00:00.000Z,317,317.09832588,1,2,7,0,0,2026-08-06T00:00:00.000Z!fsrs,2027-06-14T00:00:00.000Z,313,312.84164192,1,2,7,0,0,2026-08-05T00:00:00.000Z!fsrs,2027-04-16T00:00:00.000Z,278,278.46760619,1,2,7,0,0,2026-07-12T00:00:00.000Z!fsrs,2027-05-02T00:00:00.000Z,291,291.42724554,1,2,7,0,0,2026-07-15T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

<!-- markdownlint MD028 -->

> Let $\Omega=\mathbb{Z}$ and let $\mathcal{F}$ be the collection of subsets of $\Omega$ that are finite or cofinite. Is $\mathcal{F}$ a sigma-algebra?
>
> ---
>
> - solution: {@{$\mathcal{F}$ is not a sigma-algebra}@}
> - explanation: Although {@{complements are closed}@} (finite $\leftrightarrow$ cofinite), a sigma-algebra also requires {@{countable-union closure}@}: each {@{singleton $\{n\}$}@} is in $\mathcal{F}$, but {@{their union $\bigcup_{n\ge1}\{n\}=\mathbb{N}$}@} is {@{neither finite nor cofinite in $\mathbb{Z}$}@}, so {@{$\mathcal{F}$ is not a sigma-algebra}@}. <!--SR:!fsrs,2027-07-05T00:00:00.000Z,330,329.81882824,1,2,7,0,0,2026-08-09T00:00:00.000Z!fsrs,2027-06-14T00:00:00.000Z,313,312.84164192,1,2,7,0,0,2026-08-05T00:00:00.000Z!fsrs,2027-06-24T00:00:00.000Z,321,321.346657,1,2,7,0,0,2026-08-07T00:00:00.000Z!fsrs,2027-06-03T00:00:00.000Z,304,304.30256839,1,2,7,0,0,2026-08-03T00:00:00.000Z!fsrs,2027-06-24T00:00:00.000Z,321,321.346657,1,2,7,0,0,2026-08-07T00:00:00.000Z!fsrs,2027-06-24T00:00:00.000Z,321,321.346657,1,2,7,0,0,2026-08-07T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

<!-- markdownlint MD028 -->

> If $\mathcal{F}$ is a sigma-algebra on $\Omega$ and $B\in\mathcal{F}$, show that $\mathcal{G}=\{A\cap B:A\in\mathcal{F}\}$ is a sigma-algebra on $B$.
>
> ---
>
> - solution: {@{$\mathcal{G}$ is a sigma-algebra on $B$}@}
> - explanation: {@{Verify the three sigma-algebra axioms on space $B$}@}: {@{the whole space is $B=\Omega\cap B\in\mathcal{G}$}@}; {@{the relative complement of $E=A\cap B$ is $B\setminus E=A^c\cap B\in\mathcal{G}$}@}, and {@{countable unions satisfy $\bigcup_n(A_n\cap B)=(\bigcup_n A_n)\cap B\in\mathcal{G}$}@} since {@{$A^c$ and $\bigcup_n A_n$ lie in $\mathcal{F}$}@}, hence {@{$\mathcal{G}$ is a sigma-algebra on $B$}@}. <!--SR:!fsrs,2027-06-19T00:00:00.000Z,317,317.09832588,1,2,7,0,0,2026-08-06T00:00:00.000Z!fsrs,2027-06-03T00:00:00.000Z,304,304.30256839,1,2,7,0,0,2026-08-03T00:00:00.000Z!fsrs,2027-05-18T00:00:00.000Z,291,291.42724554,1,2,7,0,0,2026-07-31T00:00:00.000Z!fsrs,2027-06-14T00:00:00.000Z,313,312.84164192,1,2,7,0,0,2026-08-05T00:00:00.000Z!fsrs,2027-06-24T00:00:00.000Z,321,321.346657,1,2,7,0,0,2026-08-07T00:00:00.000Z!fsrs,2027-06-19T00:00:00.000Z,317,317.09832588,1,2,7,0,0,2026-08-06T00:00:00.000Z!fsrs,2027-06-14T00:00:00.000Z,313,312.84164192,1,2,7,0,0,2026-08-05T00:00:00.000Z-->
