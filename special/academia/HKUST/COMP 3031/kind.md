---
aliases:
  - COMP 3031 Scala kind
  - COMP 3031 Scala kinds
  - COMP3031 Scala kind
  - COMP3031 Scala kinds
  - HKUST COMP 3031 Scala kind
  - HKUST COMP 3031 Scala kinds
  - HKUST COMP3031 Scala kind
  - HKUST COMP3031 Scala kinds
  - Scala kind
  - Scala kinds
tags:
  - flashcard/active/special/academia/HKUST/COMP_3031/kind
  - language/in/English
---

# Scala kind

- HKUST COMP 3031

---

- see: [general/kind (type theory)](../../../../general/kind%20(type%20theory).md)

In Scala 3, {@{a _higher‑kinded type_}@} is written {@{`F[_]`}@} and represents {@{a constructor that expects one type argument}@}. It lets {@{a function be polymorphic over any container}@}: <!--SR:!fsrs,2030-04-03T00:00:00.000Z,1194,1193.66708625,1,2,9,0,0,2026-12-26T00:00:00.000Z!fsrs,2030-02-08T00:00:00.000Z,1153,1153.10014712,1,2,9,0,0,2026-12-13T00:00:00.000Z!fsrs,2030-01-29T00:00:00.000Z,1145,1145.44606232,1,2,9,0,0,2026-12-11T00:00:00.000Z!2027-01-12,286,330-->

> [!example] __generic foo__
>
> {@{A _higher‑kinded type_}@} lets {@{a function be polymorphic over any container}@}:
>
> ```Scala
> def foo[F[_], X](f: X => F[X], x: X): F[X] = f(x)
> ```
>
> {@{Calling `foo`}@} with {@{concrete constructors}@}
>
> ```Scala
> foo[List, Int](_ :: Nil, 1)          // List(1)
> foo[Option, String](Some(_), "fuel") // Option("fuel")
> ```
<!--SR:!fsrs,2029-11-12T00:00:00.000Z,1092,1091.66087084,1,2,9,0,0,2026-11-16T00:00:00.000Z!fsrs,2029-12-22T00:00:00.000Z,1122,1122.43990816,1,2,9,0,0,2026-11-26T00:00:00.000Z!2027-01-22,289,330!fsrs,2028-10-28T00:00:00.000Z,779,778.68656599,1,2,9,0,0,2026-09-10T00:00:00.000Z-->

## type functions

Scala 3 also supports {@{_type functions_}@} written as {@{`[X] =>> ...`}@}. They are equivalent to {@{a type alias with type parameters of its own}@}: <!--SR:!2027-01-05,281,330!2027-01-25,294,330!2027-01-20,287,330-->

> [!example] __type functions__
>
> Scala 3 also supports {@{_type functions_}@} written as {@{`[X] =>> ...`}@}. They are equivalent to {@{a type alias with type parameters of its own}@}:
>
> ```Scala
> foo[[X] =>> (X, X), Int](x => (x, x), 1)         // (1, 1) : (Int, Int)
> type G[X] = (X, X); foo[G, Int](x => (x, x), 1)  // (1, 1) : (Int, Int)
> ```
<!--SR:!2027-03-30,339,350!2027-04-05,345,350!2027-04-08,348,350-->

Intuitively, {@{a type function}@} is like {@{an ordinary function}@}, but accepts {@{types as arguments and output a type}@}. <!--SR:!2027-04-06,346,350!2027-03-01,327,350!2027-03-29,338,350-->

## monad example

{@{A lawful monad}@} must satisfy {@{three laws: left unit, right unit, essential-associativity}@}. <!--SR:!2026-12-30,276,330!fsrs,2029-11-02T00:00:00.000Z,1084,1083.94697941,1,2,9,0,0,2026-11-14T00:00:00.000Z-->

- _left unit_: ::@:: `M.unit(x).flatMap(f) == f(x)` <!--SR:!fsrs,2030-01-09T00:00:00.000Z,1130,1130.11601442,1,2,9,0,0,2026-12-06T00:00:00.000Z!fsrs,2029-11-12T00:00:00.000Z,1092,1091.66087084,1,2,9,0,0,2026-11-16T00:00:00.000Z-->
- _right unit_: ::@:: `m.flatMap(M.unit) == m` <!--SR:!fsrs,2029-09-12T00:00:00.000Z,1045,1045.2595081,1,2,9,0,0,2026-11-02T00:00:00.000Z!fsrs,2029-10-17T00:00:00.000Z,1072,1072.36160804,1,2,9,0,0,2026-11-10T00:00:00.000Z-->
- _essential-associativity_: ::@:: `m.flatMap(f).flatMap(g) == m.flatMap(x => f(x).flatMap(g))` <!--SR:!fsrs,2027-09-27T00:00:00.000Z,379,378.55589827,5.50426382,2,9,0,0,2026-09-13T00:00:00.000Z!fsrs,2029-03-05T00:00:00.000Z,864,864.05150394,1,2,9,0,0,2026-10-23T00:00:00.000Z-->

{@{These laws}@} guarantee that the generic `reduce` {@{behaves consistently when instantiated with a monoid}@}. Because {@{a monad}@} is {@{a property of a _type constructor_ (`F[_]`) rather than a plain type}@}, it is expressed as {@{a higher‑kinded type class}@}: <!--SR:!2027-01-11,285,330!fsrs,2029-08-29T00:00:00.000Z,1034,1033.61384781,1,2,9,0,0,2026-10-30T00:00:00.000Z!fsrs,2030-02-13T00:00:00.000Z,1157,1156.92457827,1,2,9,0,0,2026-12-14T00:00:00.000Z!2027-01-07,282,330!fsrs,2030-04-03T00:00:00.000Z,1194,1193.66708625,1,2,9,0,0,2026-12-26T00:00:00.000Z-->

> [!example] __monad trait__
>
> {@{The `Monad` trait}@} may be defined using {@{a higher-kinded type parameter `F[_]`}@}:
>
> ```Scala
> trait Monad[F[_]]:
>   def unit[T](x: T): F[T]
>   extension [T](x: F[T]):
>     def flatMap[U](f: T => F[U]): F[U]
>     def map[U](f: T => U): F[U] = flatMap(f andThen unit)
> ```
>
> {@{`unit`}@} {@{injects a value}@}, {@{`flatMap`}@} {@{chains computations}@}, and {@{`map`}@} is {@{derived from `flatMap`}@}. <!--SR:!2027-01-14,288,330!fsrs,2029-11-12T00:00:00.000Z,1092,1091.66087084,1,2,9,0,0,2026-11-16T00:00:00.000Z!fsrs,2029-09-28T00:00:00.000Z,1057,1056.88673602,1,2,9,0,0,2026-11-06T00:00:00.000Z!fsrs,2030-03-25T00:00:00.000Z,1187,1187.45608877,1,2,9,0,0,2026-12-24T00:00:00.000Z!fsrs,2029-11-12T00:00:00.000Z,1092,1091.66087084,1,2,9,0,0,2026-11-16T00:00:00.000Z!fsrs,2030-02-19T00:00:00.000Z,1161,1160.74715681,1,2,9,0,0,2026-12-16T00:00:00.000Z!fsrs,2029-12-27T00:00:00.000Z,1126,1126.27892251,1,2,9,0,0,2026-11-27T00:00:00.000Z!fsrs,2030-01-03T00:00:00.000Z,1126,1126.27892251,1,2,9,0,0,2026-12-04T00:00:00.000Z-->

{@{A concrete instance of `Monad`, `ListMonad`}@}, shows how {@{the abstraction works}@}: <!--SR:!fsrs,2029-02-10T00:00:00.000Z,846,845.59777468,1,2,9,0,0,2026-10-18T00:00:00.000Z!2027-01-10,285,330-->

> [!example] __list monad__
>
> {@{A concrete instance of `Monad`, `ListMonad`}@}, shows how {@{the abstraction works}@}:
>
> ```Scala
> given ListMonad: Monad[List] with
>   def unit[T](x: T): List[T] = x :: Nil
>   extension [T](x: List[T]):
>     def flatMap[U](f: T => List[U]): List[U] = x.flatMap(f)
> ```
>
> Because {@{`List` already implements `flatMap`}@}, the instance is {@{trivial to implement}@}. <!--SR:!fsrs,2029-12-27T00:00:00.000Z,1126,1126.27892251,1,2,9,0,0,2026-11-27T00:00:00.000Z!fsrs,2029-10-17T00:00:00.000Z,1072,1072.36160804,1,2,9,0,0,2026-11-10T00:00:00.000Z!2026-12-28,269,330!fsrs,2029-03-19T00:00:00.000Z,875,875.09742298,1,2,9,0,0,2026-10-26T00:00:00.000Z-->

Thus {@{the `Monad` type class}@} captures the semantics of both {@{constructing a singleton `List` and `flatMap` a `List`}@}. <!--SR:!fsrs,2030-01-24T00:00:00.000Z,1142,1141.61620684,1,2,9,0,0,2026-12-09T00:00:00.000Z!fsrs,2029-10-17T00:00:00.000Z,1072,1072.36160804,1,2,9,0,0,2026-11-10T00:00:00.000Z-->

### monad example motivation

{@{The advantage of monad being a type class}@} is that we can define {@{very abstract and generic operations that work for all monadic structures}@}. For example, we can define {@{`sequence`}@}, a function that converts {@{a `List[F[A]]` into `F[List[A]]`}@} for some {@{monad type constructor  `F[_]`}@}: <!--SR:!fsrs,2030-02-03T00:00:00.000Z,1149,1149.27403969,1,2,9,0,0,2026-12-12T00:00:00.000Z!fsrs,2029-08-14T00:00:00.000Z,1022,1021.94953015,1,2,9,0,0,2026-10-27T00:00:00.000Z!fsrs,2030-03-24T00:00:00.000Z,1186,1185.62486654,1,2,9,0,0,2026-12-24T00:00:00.000Z!fsrs,2029-09-27T00:00:00.000Z,1057,1056.88673602,1,2,9,0,0,2026-11-05T00:00:00.000Z!fsrs,2030-01-24T00:00:00.000Z,1142,1141.61620684,1,2,9,0,0,2026-12-09T00:00:00.000Z-->

> [!example] __`sequence`__
>
> For example, we can define {@{`sequence`}@}, a function that converts {@{a `List[F[A]]` into `F[List[A]]`}@} for some {@{monad type constructor  `F[_]`}@}:
>
> ```Scala
> def sequence[F[_]: Monad, A](as: List[F[A]]): F[List[A]] =
>   as match
>     case Nil => summon[Monad[F]].unit(Nil)
>     case fa :: fas =>
>       for (a <- fa; as <- sequence(fas)) yield a :: as
> ```
<!--SR:!fsrs,2030-01-19T00:00:00.000Z,1138,1137.78464757,1,2,9,0,0,2026-12-08T00:00:00.000Z!fsrs,2029-11-22T00:00:00.000Z,1099,1099.36699517,1,2,9,0,0,2026-11-19T00:00:00.000Z!fsrs,2029-12-18T00:00:00.000Z,1119,1118.59914239,1,2,9,0,0,2026-11-25T00:00:00.000Z-->

{@{Example uses of `sequence`}@} assuming {@{a `Monad[Option]` instance}@}: <!--SR:!fsrs,2029-03-10T00:00:00.000Z,868,867.73563853,1,2,9,0,0,2026-10-24T00:00:00.000Z!fsrs,2029-12-13T00:00:00.000Z,1115,1114.75652523,1,2,9,0,0,2026-11-24T00:00:00.000Z-->

> [!example] __`sequence` examples__
>
> {@{Example uses of `sequence`}@} assuming {@{a `Monad[Option]` instance}@}:
>
> ```Scala
> sequence(List(Some(1), Some(2), Some(3)))  // == Some(List(1, 2, 3))
> sequence(List(Some(1), None,    Some(3)))  // == None
> ```
<!--SR:!2026-12-30,276,330!fsrs,2030-02-13T00:00:00.000Z,1157,1156.92457827,1,2,9,0,0,2026-12-14T00:00:00.000Z-->

### monad related kinds

{@{A `Monad`}@} extends {@{the more basic `Applicative`}@}, which itself refines {@{a `Functor`}@}. The hierarchy is: <!--SR:!fsrs,2030-03-23T00:00:00.000Z,1185,1184.64246619,1,2,9,0,0,2026-12-24T00:00:00.000Z!fsrs,2029-12-14T00:00:00.000Z,1111,1110.91195779,1,2,9,0,0,2026-11-29T00:00:00.000Z!fsrs,2030-01-19T00:00:00.000Z,1138,1137.78464757,1,2,9,0,0,2026-12-08T00:00:00.000Z-->

- `Functor[F[_]]` ::@:: defines `map: (F[A], A => B) => F[B]`. <!--SR:!2027-01-01,277,330!fsrs,2029-11-07T00:00:00.000Z,1088,1087.80493378,1,2,9,0,0,2026-11-15T00:00:00.000Z-->
- `Applicative[F[_]]` ::@:: extends `Functor` and adds `pure: A => F[A]` and `ap: (F[A], F[A => B]) => F[B]`; it derives `map` from them. <!--SR:!fsrs,2027-07-28T00:00:00.000Z,361,361.05065372,3.99122837,2,8,0,0,2026-08-01T00:00:00.000Z!fsrs,2029-12-08T00:00:00.000Z,1111,1110.91195779,1,2,9,0,0,2026-11-23T00:00:00.000Z-->
- `Monad[F[_]]` ::@:: extends `Applicative` and adds `flatMap: (F[A], A => F[B]) => F[B]`. <!--SR:!fsrs,2028-09-28T00:00:00.000Z,752,752.450798,1,2,8,0,0,2026-09-07T00:00:00.000Z!fsrs,2029-10-17T00:00:00.000Z,1072,1072.36160804,1,2,9,0,0,2026-11-10T00:00:00.000Z-->

> [!example] __`Functor` trait__
>
> {@{`Functor[F[_]]`}@} defines {@{`map: (F[A], A => B) => F[B]`}@}.
>
> ```Scala
> trait Functor[F[_]]:
>   extension [T](x: F[T])
>     def map[U](f: T => U): F[U]
> ```
>
> Intuitively, given {@{a function `T => U` in the original context}@}, `map` applies {@{the same function in the `Functor` context `F[_]`}@}. <!--SR:!fsrs,2030-03-24T00:00:00.000Z,1186,1185.62486654,1,2,9,0,0,2026-12-24T00:00:00.000Z!fsrs,2029-02-28T00:00:00.000Z,860,860.36514366,1,2,9,0,0,2026-10-22T00:00:00.000Z!2026-12-30,276,330!fsrs,2029-10-28T00:00:00.000Z,1080,1080.08717202,1,2,9,0,0,2026-11-13T00:00:00.000Z-->

<!-- markdownlint MD028 -->

> [!example] __`Applicative` trait__
>
> {@{`Applicative[F[_]]`}@} extends {@{`Functor` and adds `pure: A => F[A]` and `ap: (F[A], F[A => B]) => F[B]`}@}; it derives {@{`map` from them}@}.
>
> ```Scala
> trait Applicative[F[_]] extends Functor[F]:
>   def pure[A](a: A): F[A]
>   extension [A](x: F[A]):
>     def ap[B](f: F[A => B]): F[B]
>     def map[B](f: A => B): F[B] = ap(pure(f))(fa)
> ```
>
> Intuitively, given {@{any type `T` (including function types)}@}, it can be lifted to {@{the `Applicative` context `F[_]`}@}. Recall that {@{`map`}@} applies {@{any given function `T => U` in the `Functor` context `F[_]`}@}, and {@{an alternative way to express this using `Applicative`}@} is to lift {@{the function to the `Applicative` context, and then apply it in said context}@}; hence {@{the need for `ap`}@}. <!--SR:!2027-01-22,291,330!fsrs,2029-11-12T00:00:00.000Z,1092,1091.66087084,1,2,9,0,0,2026-11-16T00:00:00.000Z!fsrs,2028-10-08T00:00:00.000Z,764,763.71011863,1,2,8,0,0,2026-09-05T00:00:00.000Z!fsrs,2030-02-28T00:00:00.000Z,1168,1168.38706892,1,2,9,0,0,2026-12-18T00:00:00.000Z!2026-12-28,274,330!2027-01-21,288,330!2027-01-13,287,330!fsrs,2030-01-14T00:00:00.000Z,1134,1133.95119242,1,2,9,0,0,2026-12-07T00:00:00.000Z!fsrs,2028-02-08T00:00:00.000Z,503,502.58537907,3.24197837,2,9,0,0,2026-09-23T00:00:00.000Z!fsrs,2029-09-17T00:00:00.000Z,1049,1049.13725568,1,2,9,0,0,2026-11-03T00:00:00.000Z-->

{@{`Traverse`}@} extends {@{`Functor`}@}. It can transform {@{a structure of values (`F[A]`, where `F[_]` is the structure)}@} into {@{an effect of structure of new values (`G[F[B]]`, where `G[_]` is the effect and `F[_]` is the structure)}@}: <!--SR:!2027-01-10,285,330!2027-01-18,285,330!fsrs,2028-10-03T00:00:00.000Z,756,756.20650093,1,2,8,0,0,2026-09-08T00:00:00.000Z!fsrs,2030-03-24T00:00:00.000Z,1186,1186.0509745,1,2,9,0,0,2026-12-24T00:00:00.000Z-->

> [!example] __traverse__
>
> {@{`Traverse`}@} extends {@{`Functor`}@}. It can transform {@{a structure of values (`F[A]`, where `F[_]` is the structure)}@} into {@{an effect of structure of new values (`G[F[B]]`, where `G[_]` is the effect and `F[_]` is the structure)}@}:
>
> ```Scala
> trait Traverse[F[_]] extends Functor[F]:
>   def traverse[G[_]: Applicative, A, B](fa: F[A])(f: A => G[B]): G[F[B]]
>   // derived: a structure of effects on values into an effect of structure of values
>   def sequence[G[_]: Applicative, A](fga: F[G[A]]): G[F[A]] = traverse(fga)(id)
> ```
>
> {@{Typical `sequence` implementations for other containers}@} follow {@{the same pattern}@}. For example, {@{`sequence` for the structure `List[_]`}@} is a function that converts {@{a `List[F[A]]` into `F[List[A]]`}@} for some {@{applicative type constructor `F[_]`}@}. <!--SR:!fsrs,2029-01-19T00:00:00.000Z,757,756.67025543,2.49272837,2,9,0,0,2026-12-24T00:00:00.000Z!fsrs,2030-02-14T00:00:00.000Z,1157,1156.92457827,1,2,9,0,0,2026-12-15T00:00:00.000Z!fsrs,2028-12-30T00:00:00.000Z,823,823.37893849,1,2,9,0,0,2026-09-29T00:00:00.000Z!fsrs,2030-03-05T00:00:00.000Z,1172,1172.20432607,1,2,9,0,0,2026-12-19T00:00:00.000Z!2027-01-10,285,330!fsrs,2029-11-27T00:00:00.000Z,1103,1103.2172026,1,2,9,0,0,2026-11-20T00:00:00.000Z!fsrs,2029-12-13T00:00:00.000Z,1115,1114.75652523,1,2,9,0,0,2026-11-24T00:00:00.000Z!fsrs,2028-06-16T00:00:00.000Z,684,684.3807954,1,2,8,0,0,2026-08-02T00:00:00.000Z!2027-01-05,276,330-->

{@{The Cats library (<https://typelevel.org/cats>)}@} supplies {@{many such type classes}@}, allowing {@{concise and generic code across different data types}@}. <!--SR:!fsrs,2029-01-12T00:00:00.000Z,823,823.37893849,1,2,9,0,0,2026-10-12T00:00:00.000Z!fsrs,2030-03-05T00:00:00.000Z,1167,1166.55867248,1,2,9,0,0,2026-12-24T00:00:00.000Z!fsrs,2030-04-03T00:00:00.000Z,1194,1193.66708625,1,2,9,0,0,2026-12-26T00:00:00.000Z-->

## other languages

{@{Higher‑kinded polymorphism}@} is not common {@{outside of Scala and Haskell}@}. The following snippets illustrate {@{the two main patterns used in other mainstream languages}@}. <!--SR:!fsrs,2029-03-14T00:00:00.000Z,871,871.41762991,1,2,9,0,0,2026-10-25T00:00:00.000Z!fsrs,2030-01-15T00:00:00.000Z,1130,1130.11601442,1,2,9,0,0,2026-12-12T00:00:00.000Z!fsrs,2029-10-17T00:00:00.000Z,1072,1072.36160804,1,2,9,0,0,2026-11-10T00:00:00.000Z-->

{@{In _Haskell_}@} a {@{_type class_}@} is declared with {@{`class`}@}. {@{The standard monad abstraction}@} is: <!--SR:!fsrs,2029-09-07T00:00:00.000Z,1041,1041.37962848,1,2,9,0,0,2026-11-01T00:00:00.000Z!fsrs,2029-10-17T00:00:00.000Z,1072,1072.36160804,1,2,9,0,0,2026-11-10T00:00:00.000Z!2027-01-03,279,330!fsrs,2029-11-18T00:00:00.000Z,1096,1095.51488793,1,2,9,0,0,2026-11-18T00:00:00.000Z-->

> [!example] __Haskell monad__
>
> {@{In _Haskell_}@} a {@{_type class_}@} is declared with {@{`class`}@}. {@{The standard monad abstraction}@} is:
>
> ```haskell
> class Monad m where
>   bind :: m a -> (a -> m b) -> m b
>   return :: a -> m a
> ```
<!--SR:!2026-12-30,276,330!fsrs,2028-12-23T00:00:00.000Z,740,740.29434474,2.49272837,2,9,0,0,2026-12-14T00:00:00.000Z!2027-01-04,280,330!2026-12-30,276,330-->

{@{`m`}@} is {@{a type constructor of kind `* → *`}@}; {@{the two methods}@} capture {@{the same laws that Scala’s `Monad[F[_]]` encodes}@}. <!--SR:!fsrs,2029-03-05T00:00:00.000Z,864,864.05150394,1,2,9,0,0,2026-10-23T00:00:00.000Z!fsrs,2029-08-24T00:00:00.000Z,1030,1029.72783972,1,2,9,0,0,2026-10-29T00:00:00.000Z!2027-01-27,294,330!2027-01-15,289,330-->

{@{In _OCaml_}@} there are {@{no first‑class type classes}@}, but {@{the same idea can be encoded with modules}@}: <!--SR:!2027-01-26,293,330!2027-01-16,290,330!fsrs,2030-02-24T00:00:00.000Z,1165,1164.5679841,1,2,9,0,0,2026-12-17T00:00:00.000Z-->

> [!example] __OCaml monad module__
>
> {@{In _OCaml_}@} there are {@{no first‑class type classes}@}, but {@{the same idea can be encoded with modules}@}:
>
> ```ocaml
> module type Monad = sig
>   type 'a t
>   val bind : 'a t -> ('a -> 'b t) -> 'b t
>   val return : 'a -> 'a t
> end
> ```
<!--SR:!fsrs,2030-01-25T00:00:00.000Z,1142,1141.61620684,1,2,9,0,0,2026-12-10T00:00:00.000Z!fsrs,2029-11-13T00:00:00.000Z,1092,1091.66087084,1,2,9,0,0,2026-11-17T00:00:00.000Z!2027-01-23,292,330-->

{@{The signature}@} is {@{a _module type_}@}; {@{concrete modules}@} can be passed as {@{arguments to functions that need monadic behaviour}@}. <!--SR:!2027-01-05,281,330!2027-01-10,285,330!fsrs,2029-12-08T00:00:00.000Z,1111,1110.91195779,1,2,9,0,0,2026-11-23T00:00:00.000Z!2027-01-19,286,330-->

{@{Other ecosystems}@} (e.g. {@{Rust}@} with {@{the `Monad` trait in libraries}@}, or {@{Kotlin’s}@} {@{`Arrow`}@}) follow {@{similar patterns}@}, but {@{Scala and Haskell}@} remain {@{the most idiomatic for higher‑kinded abstractions}@}. <!--SR:!fsrs,2029-10-17T00:00:00.000Z,1072,1072.36160804,1,2,9,0,0,2026-11-10T00:00:00.000Z!fsrs,2029-09-06T00:00:00.000Z,1040,1039.96344033,1,2,9,0,0,2026-11-01T00:00:00.000Z!fsrs,2030-01-09T00:00:00.000Z,1126,1126.27892251,1,2,9,0,0,2026-12-10T00:00:00.000Z!2027-01-10,285,330!fsrs,2030-01-24T00:00:00.000Z,1142,1141.61620684,1,2,9,0,0,2026-12-09T00:00:00.000Z!fsrs,2029-08-19T00:00:00.000Z,1026,1025.83973773,1,2,9,0,0,2026-10-28T00:00:00.000Z!fsrs,2029-12-06T00:00:00.000Z,1110,1109.50126871,1,2,9,0,0,2026-11-22T00:00:00.000Z!fsrs,2029-11-08T00:00:00.000Z,1088,1087.80493378,1,2,9,0,0,2026-11-16T00:00:00.000Z-->
