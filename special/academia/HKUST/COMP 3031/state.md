---
aliases:
  - COMP 3031 Scala state
  - COMP 3031 Scala states
  - COMP3031 Scala state
  - COMP3031 Scala states
  - HKUST COMP 3031 Scala state
  - HKUST COMP 3031 Scala states
  - HKUST COMP3031 Scala state
  - HKUST COMP3031 Scala states
  - Scala state
  - Scala states
tags:
  - flashcard/active/special/academia/HKUST/COMP_3031/state
  - language/in/English
---

# Scala state

- HKUST COMP 3031

---

- see: [general/state (computer science)](../../../../general/state%20(computer%20science).md)

{@{__State__}@} is the notion that {@{a program can carry data that changes over time}@}, breaking {@{referential transparency}@}. In {@{functional programming}@} we usually {@{try to avoid it}@}, but in {@{many practical systems – such as databases or user interfaces}@} – {@{mutable state is unavoidable}@}. The following sections describe how {@{Scala models state and why it matters for reasoning about programs}@}. <!--SR:!2026-12-29,270,330!fsrs,2030-01-09T00:00:00.000Z,1126,1126.27892251,1,2,9,0,0,2026-12-10T00:00:00.000Z!fsrs,2030-03-02T00:00:00.000Z,1164,1164.15719961,1,2,9,0,0,2026-12-24T00:00:00.000Z!fsrs,2029-10-05T00:00:00.000Z,1057,1056.88673602,1,2,9,0,0,2026-11-13T00:00:00.000Z!fsrs,2029-09-05T00:00:00.000Z,1034,1033.61384781,1,2,9,0,0,2026-11-06T00:00:00.000Z!fsrs,2029-12-14T00:00:00.000Z,1111,1110.91195779,1,2,9,0,0,2026-11-29T00:00:00.000Z!2026-12-28,269,330!fsrs,2030-01-30T00:00:00.000Z,1142,1141.61620684,1,2,9,0,0,2026-12-15T00:00:00.000Z-->

## substitution model

{@{The λ‑calculus}@} treats {@{a program as a series of substitutions}@}. {@{A function application `f(v)`}@} is rewritten by replacing {@{the formal parameter with the actual argument in the body}@}: <!--SR:!fsrs,2029-10-04T00:00:00.000Z,1057,1056.88673602,1,2,9,0,0,2026-11-12T00:00:00.000Z!2027-01-02,273,330!2026-12-30,271,330!fsrs,2029-12-14T00:00:00.000Z,1111,1110.91195779,1,2,9,0,0,2026-11-29T00:00:00.000Z-->

> [!example] __substitution rule__
>
> {@{The substitution rule}@} rewrites {@{a function application by substituting the argument for the parameter}@}:
>
> ```Scala
> def f(x: Int) = x + 1
> f(3)  // → 3 + 1 → 4
> ```
<!--SR:!fsrs,2029-12-20T00:00:00.000Z,1115,1114.75652523,1,2,9,0,0,2026-12-01T00:00:00.000Z!fsrs,2029-10-24T00:00:00.000Z,1072,1072.36160804,1,2,9,0,0,2026-11-17T00:00:00.000Z-->

{@{This rewriting}@} is {@{deterministic}@}, so if {@{a program terminates it always yields the same result}@}. {@{The Church–Rosser theorem}@} guarantees that {@{any two valid rewrite sequences converge to the same value}@}. A concrete illustration uses {@{`iterate` and `square`}@}: <!--SR:!2027-01-05,276,330!fsrs,2029-09-29T00:00:00.000Z,1053,1053.01305103,1,2,9,0,0,2026-11-11T00:00:00.000Z!2026-12-31,272,330!2027-01-02,273,330!fsrs,2030-03-06T00:00:00.000Z,1168,1168.38706892,1,2,9,0,0,2026-12-24T00:00:00.000Z!fsrs,2029-12-25T00:00:00.000Z,1119,1118.59914239,1,2,9,0,0,2026-12-02T00:00:00.000Z-->

> [!example] __rewrite of `iterate`__
>
> {@{Rewriting steps}@} for {@{`iterate(1, square, 3)`}@}:
>
> ```Scala
> iterate(1, square, 3)
> // → if 1 == 0 then 3 else iterate(0, square, square(3))
> // → iterate(0, square, square(3))
> // → iterate(0, square, 9)
> // → if 0 == 0 then 9 else iterate(-1, square, square(9))
> // → 9
> ```
>
> {@{The sequence}@} ends with {@{the same result regardless of the order}@} in which {@{sub‑expressions are reduced}@}. <!--SR:!fsrs,2029-11-14T00:00:00.000Z,1088,1087.80493378,1,2,9,0,0,2026-11-22T00:00:00.000Z!fsrs,2029-12-14T00:00:00.000Z,1111,1110.91195779,1,2,9,0,0,2026-11-29T00:00:00.000Z!fsrs,2030-03-05T00:00:00.000Z,1167,1166.55867248,1,2,9,0,0,2026-12-24T00:00:00.000Z!fsrs,2029-10-04T00:00:00.000Z,1057,1056.88673602,1,2,9,0,0,2026-11-12T00:00:00.000Z!fsrs,2030-01-03T00:00:00.000Z,1126,1126.27892251,1,2,9,0,0,2026-12-04T00:00:00.000Z-->

## statefulness

{@{A _stateful object_}@} is one whose {@{behaviour depends on a history of updates}@}. Typical implementations use {@{mutable variables (`var`) or private fields that can be changed by methods}@}. <!--SR:!fsrs,2029-09-09T00:00:00.000Z,1037,1037.49777357,1,2,9,0,0,2026-11-07T00:00:00.000Z!fsrs,2029-10-04T00:00:00.000Z,1057,1056.88673602,1,2,9,0,0,2026-11-12T00:00:00.000Z!fsrs,2029-11-19T00:00:00.000Z,1092,1091.66087084,1,2,9,0,0,2026-11-23T00:00:00.000Z-->

> [!example] __`BankAccount`__
>
> {@{A _stateful object_}@} is one whose {@{behaviour depends on a history of updates}@}. Typical implementations use {@{mutable variables (`var`) or private fields that can be changed by methods}@}.
>
> ```Scala
> class BankAccount:
>   private var balance = 0
>   def deposit(amount: Int): Unit =
>     if amount > 0 then balance += amount
>   def withdraw(amount: Int): Int =
>     if 0 < amount && amount <= balance then
>       balance -= amount; balance
>     else throw new IllegalArgumentException("insufficient funds")
> ```
>
> {@{The field `balance`}@} is mutated by {@{`deposit` and `withdraw`}@}, so {@{two calls to the same object can produce different results}@}. <!--SR:!fsrs,2030-01-30T00:00:00.000Z,1142,1141.61620684,1,2,9,0,0,2026-12-15T00:00:00.000Z!fsrs,2030-01-30T00:00:00.000Z,1142,1141.61620684,1,2,9,0,0,2026-12-15T00:00:00.000Z!fsrs,2030-03-04T00:00:00.000Z,1166,1165.5706412,1,2,9,0,0,2026-12-24T00:00:00.000Z!fsrs,2029-09-29T00:00:00.000Z,1053,1053.01305103,1,2,9,0,0,2026-11-11T00:00:00.000Z!fsrs,2029-11-12T00:00:00.000Z,1086,1086.39241182,1,2,9,0,0,2026-11-22T00:00:00.000Z!fsrs,2029-11-04T00:00:00.000Z,1080,1080.08717202,1,2,9,0,0,2026-11-20T00:00:00.000Z-->

{@{Scala objects}@} are {@{instances of classes}@}, therefore an instance that {@{contains a mutable field is (usually; see below) stateful}@}. {@{A proxy class}@} delegating to {@{another stateful object also carries state}@}: <!--SR:!fsrs,2029-12-14T00:00:00.000Z,1111,1110.91195779,1,2,9,0,0,2026-11-29T00:00:00.000Z!fsrs,2029-11-19T00:00:00.000Z,1092,1091.66087084,1,2,9,0,0,2026-11-23T00:00:00.000Z!fsrs,2029-12-15T00:00:00.000Z,1111,1110.91195779,1,2,9,0,0,2026-11-30T00:00:00.000Z!2027-01-05,276,330!2027-01-04,275,330-->

> [!example] __stateful proxy__
>
> {@{The wrapper}@} forwards operations but shares {@{the underlying account’s state}@}:
>
> ```Scala
> class BankAccountProxy(ba: BankAccount):
>   def deposit(amount: Int): Unit = ba.deposit(amount)
>   def withdraw(amount: Int): Int = ba.withdraw(amount)
> ```
<!--SR:!fsrs,2029-10-30T00:00:00.000Z,1076,1076.22532725,1,2,9,0,0,2026-11-19T00:00:00.000Z!fsrs,2029-10-15T00:00:00.000Z,1065,1064.62815785,1,2,9,0,0,2026-11-15T00:00:00.000Z-->

{@{Instances of `BankAccountProxy`}@} are {@{stateful}@} because they expose {@{the mutable behaviour of the wrapped account}@}, showing that {@{statefulness is _infectious_}@}. <!--SR:!fsrs,2030-01-30T00:00:00.000Z,1142,1141.61620684,1,2,9,0,0,2026-12-15T00:00:00.000Z!fsrs,2030-03-05T00:00:00.000Z,1167,1166.55867248,1,2,9,0,0,2026-12-24T00:00:00.000Z!fsrs,2030-03-15T00:00:00.000Z,1175,1174.61401324,1,2,9,0,0,2026-12-26T00:00:00.000Z!fsrs,2030-02-10T00:00:00.000Z,1149,1149.27403969,1,2,9,0,0,2026-12-19T00:00:00.000Z-->

Sometimes, {@{a function}@} may be either {@{stateless or stateful depending on the function inputs}@}. For example, {@{a lazy list built with a mutable field to cache the `tail`}@} is either {@{stateless or stateful}@} depending if {@{the `tail` expression `tl` is stateful}@}: <!--SR:!2026-12-29,270,330!fsrs,2029-10-10T00:00:00.000Z,1061,1060.7584061,1,2,9,0,0,2026-11-14T00:00:00.000Z!fsrs,2030-01-09T00:00:00.000Z,1126,1126.27892251,1,2,9,0,0,2026-12-10T00:00:00.000Z!fsrs,2029-10-10T00:00:00.000Z,1061,1060.7584061,1,2,9,0,0,2026-11-14T00:00:00.000Z!fsrs,2029-12-14T00:00:00.000Z,1111,1110.91195779,1,2,9,0,0,2026-11-29T00:00:00.000Z-->

> [!example] __mutable tail list implementation__
>
> {@{A lazy list built with a mutable field to cache the `tail`}@} is either {@{stateless or stateful}@} depending if {@{the `tail` expression `tl` is stateful}@}:
>
> ```Scala
> def cons[T](hd: T, tl: => TailLazyList[T]) = new TailLazyList[T]:
>   private var tlOpt: Option[TailLazyList[T]] = None
>   def tail: T =
>     tlOpt match
>       case Some(x) => x
>       case None =>
>         tlOpt = Some(tl); tail
> ```
<!--SR:!fsrs,2029-10-24T00:00:00.000Z,1072,1072.36160804,1,2,9,0,0,2026-11-17T00:00:00.000Z!fsrs,2030-03-05T00:00:00.000Z,1167,1166.55867248,1,2,9,0,0,2026-12-24T00:00:00.000Z!fsrs,2030-01-09T00:00:00.000Z,1126,1126.27892251,1,2,9,0,0,2026-12-10T00:00:00.000Z-->

## `var`

{@{Variables declared with `var`}@} can be {@{reassigned}@}: <!--SR:!fsrs,2029-10-15T00:00:00.000Z,1065,1064.62815785,1,2,9,0,0,2026-11-15T00:00:00.000Z!fsrs,2030-03-16T00:00:00.000Z,1176,1176.0199518,1,2,9,0,0,2026-12-26T00:00:00.000Z-->

> [!example] __`var__
>
> {@{Variables declared with `var`}@} can be {@{reassigned}@}:
>
> ```Scala
> var x: String = "abc"
> x = "hi"  // fails if `val` instead of `var` is used
> ```
<!--SR:!fsrs,2029-09-29T00:00:00.000Z,1053,1053.01305103,1,2,9,0,0,2026-11-11T00:00:00.000Z!2027-01-04,275,330-->

## operational equivalence

{@{_Referential transparency_}@} relies on {@{immutable values}@}. When {@{`val x = E; val y = E` where `E` is an expression}@} holds, the two bindings are {@{considered identical}@}. {@{Mutable assignments}@} break {@{this property: different objects created with the same expression may behave differently}@}. <!--SR:!fsrs,2030-02-04T00:00:00.000Z,1145,1145.44606232,1,2,9,0,0,2026-12-17T00:00:00.000Z!fsrs,2029-10-04T00:00:00.000Z,1057,1056.88673602,1,2,9,0,0,2026-11-12T00:00:00.000Z!fsrs,2030-01-30T00:00:00.000Z,1142,1141.61620684,1,2,9,0,0,2026-12-15T00:00:00.000Z!2026-12-31,272,330!fsrs,2029-10-04T00:00:00.000Z,1057,1056.88673602,1,2,9,0,0,2026-11-12T00:00:00.000Z!fsrs,2029-10-19T00:00:00.000Z,1068,1068.495917,1,2,9,0,0,2026-11-16T00:00:00.000Z-->

{@{Two definitions `x` and `y` are _operationally equivalent_}@} if {@{every possible sequence of operations applied to them yields indistinguishable results}@}. A test consists of executing {@{a program fragment `S` that uses `x` and `y`}@}, then creating {@{a copy `S'` where all occurrences of `y` are replaced by `x`}@}. If {@{the outcomes differ}@}, the two values are {@{not equivalent}@}. <!--SR:!fsrs,2030-01-25T00:00:00.000Z,1138,1137.78464757,1,2,9,0,0,2026-12-14T00:00:00.000Z!fsrs,2030-01-30T00:00:00.000Z,1142,1141.61620684,1,2,9,0,0,2026-12-15T00:00:00.000Z!fsrs,2029-10-10T00:00:00.000Z,1061,1060.7584061,1,2,9,0,0,2026-11-14T00:00:00.000Z!2027-01-03,274,330!fsrs,2029-10-05T00:00:00.000Z,1057,1056.88673602,1,2,9,0,0,2026-11-13T00:00:00.000Z!fsrs,2029-10-15T00:00:00.000Z,1065,1064.62815785,1,2,9,0,0,2026-11-15T00:00:00.000Z-->

> [!example] __operational equivalence test__
>
> {@{The two programs}@} produce {@{different results}@}, so {@{`x` and `y` are not _operationally equivalent_}@}.
>
> ```Scala
> val x = BankAccount()
> val y = BankAccount()
> // S :  x.deposit(30); y.withdraw(20)
> // S':  x.deposit(30); x.withdraw(20)
> ```
>
> If we define {@{`val y = x`}@}, {@{no test can distinguish them}@}; they are {@{operationally the same}@}. <!--SR:!fsrs,2030-01-03T00:00:00.000Z,1126,1126.27892251,1,2,9,0,0,2026-12-04T00:00:00.000Z!fsrs,2029-09-29T00:00:00.000Z,1053,1053.01305103,1,2,9,0,0,2026-11-11T00:00:00.000Z!fsrs,2030-02-14T00:00:00.000Z,1153,1153.10014712,1,2,9,0,0,2026-12-19T00:00:00.000Z!2027-01-03,274,330!fsrs,2030-01-31T00:00:00.000Z,1142,1141.61620684,1,2,9,0,0,2026-12-16T00:00:00.000Z!fsrs,2029-12-14T00:00:00.000Z,1111,1110.91195779,1,2,9,0,0,2026-11-29T00:00:00.000Z-->

{@{The λ‑calculus substitution model}@} replaces {@{a variable by its defining expression}@}. It works for {@{immutable values but fails when mutable state is involved}@}, because replacing {@{a reference with another object changes behaviour}@}. <!--SR:!fsrs,2029-10-05T00:00:00.000Z,1057,1056.88673602,1,2,9,0,0,2026-11-13T00:00:00.000Z!fsrs,2029-10-05T00:00:00.000Z,1057,1056.88673602,1,2,9,0,0,2026-11-13T00:00:00.000Z!fsrs,2029-10-19T00:00:00.000Z,1068,1068.495917,1,2,9,0,0,2026-11-16T00:00:00.000Z!fsrs,2029-10-04T00:00:00.000Z,1057,1056.88673602,1,2,9,0,0,2026-11-12T00:00:00.000Z-->

> [!example] __substitution failure__
>
> {@{The λ‑calculus substitution model}@} replaces {@{a variable by its defining expression}@}. It works for {@{immutable values but fails when mutable state is involved}@}, because replacing {@{a reference with another object changes behaviour}@}.
>
> ```Scala
> val x = BankAccount()
> val y = x          // y refers to the same account
> // Substituting y with BankAccount() would change the program
> ```
<!--SR:!2026-12-31,272,330!fsrs,2029-09-29T00:00:00.000Z,1053,1053.01305103,1,2,9,0,0,2026-11-11T00:00:00.000Z!fsrs,2030-03-05T00:00:00.000Z,1167,1166.55867248,1,2,9,0,0,2026-12-24T00:00:00.000Z!fsrs,2029-09-29T00:00:00.000Z,1053,1053.01305103,1,2,9,0,0,2026-11-11T00:00:00.000Z-->

{@{A model more robust than the substitution model}@} introduces {@{a store that tracks mutable objects}@}, but this adds {@{considerable complexity}@}. <!--SR:!fsrs,2029-11-14T00:00:00.000Z,1088,1087.80493378,1,2,9,0,0,2026-11-22T00:00:00.000Z!fsrs,2030-03-01T00:00:00.000Z,1163,1162.74017423,1,2,9,0,0,2026-12-24T00:00:00.000Z!fsrs,2030-03-05T00:00:00.000Z,1167,1166.9806433,1,2,9,0,0,2026-12-24T00:00:00.000Z-->
