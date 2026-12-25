---
aliases:
  - COMP 3031 Scala
  - COMP 3031 Scala 3
  - COMP3031 Scala
  - COMP3031 Scala 3
  - HKUST COMP 3031 Scala
  - HKUST COMP 3031 Scala 3
  - HKUST COMP3031 Scala
  - HKUST COMP3031 Scala 3
  - Scala
  - Scala 3
tags:
  - flashcard/active/special/academia/HKUST/COMP_3031/Scala_3
  - language/in/English
---

# Scala 3

- HKUST COMP 3031

{@{__Scala__}@} is {@{a strongly statically typed high-level general-purpose programming language}@} that supports {@{both object-oriented programming and functional programming}@}. <!--SR:!fsrs,2029-10-30T00:00:00.000Z,1161,1160.74715681,1,2,9,0,0,2026-08-26T00:00:00.000Z!fsrs,2029-11-07T00:00:00.000Z,1168,1168.38706892,1,2,9,0,0,2026-08-27T00:00:00.000Z!fsrs,2029-10-24T00:00:00.000Z,1157,1156.92457827,1,2,9,0,0,2026-08-24T00:00:00.000Z-->

## entry points

Unlike {@{the interactive REPL or worksheet}@}, {@{a _stand-alone_ Scala application}@} is packaged as {@{a compiled class that can be launched from the command line}@}. {@{Every executable program}@} must expose {@{an entry point}@}—typically {@{a `main` method inside an object}@}. <!--SR:!2028-10-09,893,449!2028-05-20,776,440!2028-09-21,872,449!2028-05-10,767,440!2028-04-23,752,435!2028-09-04,858,449-->

### traditional entry points

> [!example] __traditional entry point__
>
> {@{This pattern}@} mirrors {@{Java's classic `public static void main(String[] args)`}@}.
>
> ```Scala
> object Hello {
>  def main(args: Array[String]): Unit =
>     println("hello world!")
> }
> ```
<!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

- __Object__ ::@:: – The container for the static-like entry point. <!--SR:!2028-11-16,928,449!2028-10-05,889,449-->
- __Main signature__ ::@:: – `def main(args: Array[String]): Unit` is required; it receives command-line arguments as a string array and returns `Unit`. <!--SR:!2028-08-28,851,449!2028-10-17,901,449-->
- __Invocation__ ::@:: – After compilation, run with `scala Hello`. <!--SR:!2028-09-17,868,449!2028-10-23,904,449-->

### annotated entry points

{@{Scala 3}@} introduces {@{the `@main` annotation}@} to {@{simplify program entry points}@}. {@{A top-level function annotated with `@scala.annotation.main`}@} becomes {@{an executable}@}: <!--SR:!2028-08-07,830,449!2028-11-09,921,449!2028-11-01,913,449!2028-10-17,898,449!2028-05-27,782,440-->

> [!example] __annotated entry point__
>
> {@{A top-level function annotated with `@main`}@} becomes {@{an executable}@}:
>
> ```Scala
> import scala.annotation.main
>
> @main def birthday(name: String, age: Int): Unit =
>   println(s"Happy birthday, $name! $age years old already!")
> ```
<!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

- __Parameters__ ::@:: – Each parameter corresponds to a command-line argument. <!--SR:!2028-05-22,777,440!2028-05-14,771,440-->
- __Automatic conversion__ ::@:: – Argument types are inferred from the function signature (e.g., `String`, `Int`). <!--SR:!2028-07-04,796,440!2028-06-06,791,440-->
- __Invocation__ ::@:: – Compile and run with `scala birthday <name> <age>`. <!--SR:!2028-05-22,778,440!2028-07-21,813,440-->

{@{The annotated function}@} automatically generates {@{a `main` method}@}, {@{eliminating boilerplate}@}. <!--SR:!2028-09-11,865,449!2028-08-25,845,449!2028-05-18,774,440-->

## type system

Every piece of data in Scala has {@{a type}@}. <!--SR:!fsrs,2029-08-22T00:00:00.000Z,1111,1110.91195779,1,2,9,0,0,2026-08-07T00:00:00.000Z-->

### primitive types

{@{Primitive types}@} are {@{the most basic types in Scala}@} and {@{make up all other types}@}. The list of primitive types are {@{as in Java}@}, but are {@{capitalized}@}. <!--SR:!fsrs,2029-11-13T00:00:00.000Z,1172,1172.20432607,1,2,9,0,0,2026-08-29T00:00:00.000Z!fsrs,2029-08-23T00:00:00.000Z,1111,1110.91195779,1,2,9,0,0,2026-08-08T00:00:00.000Z!fsrs,2030-03-19T00:00:00.000Z,1267,1267.08647061,1,2,9,0,0,2026-09-29T00:00:00.000Z!fsrs,2028-04-15T00:00:00.000Z,580,580.47947705,5.00637887,2,9,0,0,2026-09-13T00:00:00.000Z!fsrs,2029-08-28T00:00:00.000Z,1115,1114.75652523,1,2,9,0,0,2026-08-09T00:00:00.000Z-->

- `Boolean` ::@:: Either true or false. Example: `true`, `false` <!--SR:!fsrs,2029-12-28T00:00:00.000Z,1206,1206.48213635,1,2,9,0,0,2026-09-09T00:00:00.000Z!fsrs,2029-09-11T00:00:00.000Z,1126,1126.27892251,1,2,9,0,0,2026-08-12T00:00:00.000Z-->
- `Char` ::@:: A single character. Example: `'a'`, `'3'`, `' '` <!--SR:!fsrs,2029-07-02T00:00:00.000Z,1072,1072.36160804,1,2,9,0,0,2026-07-26T00:00:00.000Z!fsrs,2030-03-24T00:00:00.000Z,1271,1270.8605613,1,2,9,0,0,2026-09-30T00:00:00.000Z-->
- `Double` ::@:: A floating point number with double precision \(15 to 17 significant figures\). One can effectively treat it as a decimal number for most purposes. Example: `42d`, `5.`, `6.29d`, `3.12D`, `3.14` <!--SR:!fsrs,2029-08-03T00:00:00.000Z,1096,1095.51488793,1,2,9,0,0,2026-08-03T00:00:00.000Z!fsrs,2030-03-04T00:00:00.000Z,1256,1255.75476993,1,2,9,0,0,2026-09-25T00:00:00.000Z-->
- `Float` ::@:: A floating point number with single precision \(6 to 9 significant figures\). One can effectively treat it as a decimal number for most purposes. Example: `42f`, `1.f`, `3.14f`, `9.20F` <!--SR:!fsrs,2029-12-29T00:00:00.000Z,1206,1206.48213635,1,2,9,0,0,2026-09-10T00:00:00.000Z!fsrs,2029-05-18T00:00:00.000Z,1037,1037.49777357,1,2,9,0,0,2026-07-16T00:00:00.000Z-->
- `Int` ::@:: An integer. Example: `42` <!--SR:!fsrs,2029-12-28T00:00:00.000Z,1206,1206.48213635,1,2,9,0,0,2026-09-09T00:00:00.000Z!fsrs,2029-11-14T00:00:00.000Z,1172,1172.20432607,1,2,9,0,0,2026-08-30T00:00:00.000Z-->

{@{This categorization of "primitive types"}@} is not {@{very _rigorous_}@}. See {@{_top types_}@} instead. <!--SR:!2028-07-17,809,435!2028-09-02,856,449!2028-05-19,775,440-->

### function types

{@{Function types}@} are written as {@{`(<arg type 1>, ... <arg type N>) => <return type>`}@}. If {@{there is exactly 1 argument}@}, then {@{parentheses \(`()`\) are optional}@}. <!--SR:!2027-04-30,459,390!2027-06-09,493,399!2027-07-17,528,399!2027-05-14,473,390-->

Functions types that {@{accept no arguments}@} are written as {@{`() => <return type>`}@}. Compare this with {@{call-by-name syntax `=> <return type>`}@}. <!--SR:!2027-06-22,506,399!2027-06-10,494,399!2027-05-26,482,390-->

{@{_Currying_ a multiple argument function}@} converts {@{the function into a sequence of functions that each takes a single argument}@}. The curried function type is {@{`<arg type 1> => ... => <arg type N> => <return type>`}@}. To support this, {@{function type}@} is {@{right-associative}@}, i.e. {@{`A => B => C` is `A => (B => C)`}@}. <!--SR:!2027-07-06,518,399!2027-06-18,502,399!2027-06-28,512,399!2027-06-23,507,399!2027-07-04,517,399!2027-05-10,469,390-->

#### function type variance

{@{A unary function type `A => B`}@} is {@{__contravariant__ in its parameter type `A`}@} and {@{__covariant__ in its result type `B`}@}. Formally, for {@{any types `A1`, `A2`, `B1`, `B2`}@} we have {@{`If A2 <: A1 and B1 <: B2 then A1 => B1 <: A2 => B2`}@}. The rule can be read as: a function that accepts {@{a _more general_ argument (`A1`)}@} and produces {@{a _more specific_ result (`B1`)}@} is itself {@{more specialized than one}@} that accepts {@{a _specific_ argument (`A2`)}@} and returns {@{a _general_ result (`B2`)}@}. <!--SR:!2028-04-12,741,435!2028-11-05,917,449!2028-07-14,806,440!2028-05-19,775,440!2028-11-11,923,449!2028-10-03,884,449!2028-10-22,903,449!2028-09-06,860,449!2028-11-07,919,449!2028-08-07,827,449-->

For example, {@{`AnyVal => Orange`}@} is {@{a subtype of `Int => Fruit`}@}, because {@{the parameter type `AnyVal` is a supertype of `Int`}@} and {@{the result type `Orange` is a subtype of `Fruit`}@}. <!--SR:!2028-06-25,787,435!2028-11-10,922,449!2028-11-12,924,449!2028-06-02,787,440-->

When a function has {@{several parameters}@}, {@{each parameter's variance}@} is {@{considered independently}@}. {@{The general rule for _n_-ary functions}@} is that the overall function type is {@{contravariant in all argument positions}@} and {@{covariant in the result}@}. This may be derived by {@{currying the _n_-ary function}@}. Curried functions are {@{simply nested unary functions}@}. {@{Variance rules}@} apply {@{at each level}@}: {@{`f: (A, B) => C  ≡  f : A => B => C  ≡  f : A => (B => C)`}@}. For {@{the outermost function}@}, {@{`A` is contravariant while `B => C` is covariant}@}. {@{Covariance of `B => C`}@} means that {@{`B` is contravariant and `C` is covariant}@}. Thus {@{`AnyVal => AnyRef => Orange`}@} can be used where {@{an `Int => String => Fruit` is required}@}. <!--SR:!2028-10-19,903,449!2028-09-30,881,449!2028-05-13,770,440!2028-09-17,871,449!2028-09-27,881,449!2028-07-04,796,440!2028-09-01,855,449!2028-05-09,766,440!2028-09-23,877,449!2028-10-23,904,449!2028-11-18,930,449!2028-05-15,771,440!2028-05-28,783,440!2028-07-26,818,440!2028-11-11,923,449!2028-07-23,815,435!2028-04-25,753,435-->

The above {@{nested application of variance}@} also applies if function types are used as {@{argument types of another function type}@}. <!--SR:!2028-09-04,855,449!2028-05-24,779,440-->

### top types

At {@{the apex}@} of Java's \(not Scala's\) type system sits {@{`java.lang.Object`}@}, the root of {@{all Java-based classes}@}. {@{Above and beneath}@} this, Scala introduces {@{three core abstract types}@} that form {@{the foundation for its own hierarchy}@}. <!--SR:!2028-09-10,861,449!2028-11-10,922,449!2028-05-29,784,440!2028-06-07,791,440!2028-07-08,797,440!2028-11-02,914,449-->

- `scala.Any` ::@:: The ultimate base type of every value in Scala (both primitives and references). Key methods include `==`, `!=`, `equals`, `hashCode`, `toString`. <!--SR:!2028-10-13,897,449!2028-08-20,843,449-->
- `scala.AnyRef` ::@:: Alias for `java.lang.Object`; the root of all reference types. Inherited by Java and Scala classes. <!--SR:!2028-11-18,930,449!2028-10-10,894,449-->
- `scala.AnyVal` ::@:: Base type for all value types (the Scala equivalents of Java primitives). Provides a lightweight, non-boxed representation. <!--SR:!2028-09-02,856,449!2028-07-08,797,435-->

{@{These three types}@} form {@{a _diamond_ at the top of the hierarchy}@}: {@{`scala.Any`}@} is {@{the supertype of both `scala.AnyRef` and `scala.AnyVal`}@}, and these two subtypes are {@{otherwise disjoint}@}. <!--SR:!2028-04-24,752,435!2028-08-19,839,449!2028-08-24,844,449!2028-04-21,750,435!2028-10-19,900,449-->

### nothing type

At {@{the opposite extreme}@} lies {@{`scala.Nothing`}@}, {@{a _bottom type_}@} that is {@{a subtype of every other type in Scala}@}. Although it has {@{no runtime representation}@}—there is {@{never an actual value of type `Nothing`}@}—it plays {@{a pivotal role}@}: \(annotation: 2 items: {@{abnormal termination, empty collections}@}\) <!--SR:!2028-08-10,833,440!2028-10-27,911,449!2028-04-13,742,435!2028-09-28,882,449!2028-08-20,843,449!2028-11-03,918,449!2028-08-07,827,440!2028-10-12,893,449-->

- __Abnormal termination__ ::@:: – Functions that throw exceptions or otherwise terminate abruptly can be typed as returning `Nothing`. <!--SR:!2028-08-20,843,449!2028-08-28,848,440-->
- __Empty collections__ ::@:: – An empty list, for example, can be given the type `List[Nothing]`, which is then safely subtyped to any `List[T]`. <!--SR:!2028-08-25,845,449!2028-11-23,935,449-->

Because {@{`Nothing` can inhabit any type position}@}, it provides a powerful tool for expressing {@{impossibility or divergence within Scala's static type system}@}. <!--SR:!2028-10-17,898,449!2028-08-26,849,449-->

### type inference

{@{Scala's compiler}@} performs {@{_type inference_}@} by examining {@{the syntactic structure of an expression}@} and determining {@{the most specific type that can represent all possible values it may evaluate to}@}. For {@{complex expressions such as conditionals}@}, the compiler follows {@{a two-step process}@}: \(annotation: 2 items: {@{infer branches → compute least upper bound}@}\) <!--SR:!2028-10-15,899,449!2028-05-15,771,440!2028-09-03,857,449!2028-07-04,793,440!2028-09-19,873,449!2028-11-02,917,449!2028-10-22,903,449-->

1. __Infer the types of each branch__ ::@:: – Each `then` and `else` clause is typed independently in the surrounding context. <!--SR:!2028-09-19,870,449!2028-08-14,837,449-->
2. __Compute the least upper bound (LUB)__ ::@:: – The resulting type of the conditional is the _least common supertype_ of the two branch types, the smallest type that subsumes both. <!--SR:!2028-11-04,916,449!2028-07-28,817,440-->

If one branch's type {@{cannot be a subtype of the other}@}, Scala may {@{widen to a more general type}@} or, in {@{certain contexts}@}, resort to {@{intersection types}@}. However, for {@{simple cases involving primitive values}@}, {@{the LUB}@} is usually {@{a value class such as `AnyVal`}@}. <!--SR:!2028-10-04,888,449!2028-06-06,790,440!2028-09-09,863,449!2028-04-30,758,435!2028-11-22,934,449!2028-11-20,932,449!2028-07-05,797,440-->

> [!example] __type inference of `if-then-else` branch__
>
> Example: {@{`if true then 1 else false`}@}
>
> - {@{The _then_ branch}@} contains {@{the integer literal `1`}@}, which has {@{type `Int`}@}.
> - {@{The _else_ branch}@} contains {@{the boolean literal `false`}@}, which has {@{type `Boolean`}@}.
>
> {@{`Int` and `Boolean`}@} are both {@{direct subclasses of `AnyVal`}@}. {@{Their least upper bound}@} is therefore {@{`AnyVal`}@}. Consequently, {@{the compiler}@} infers {@{the entire conditional expression to have type `AnyVal`}@}, not {@{`Int`, `Boolean`, `Object`, or `Any`}@}. <!--SR:!2028-10-28,912,449!2028-05-23,779,440!2028-06-06,791,440!2028-07-06,795,440!2028-10-07,891,449!2028-08-15,838,449!2028-07-21,813,435!2028-09-27,881,449!2028-08-23,843,449!2028-08-19,842,440!2028-10-09,893,449!2028-05-19,775,440!2028-08-18,838,449!2028-09-21,875,449-->

{@{The inference algorithm}@} guarantees that {@{the resulting type}@} can represent {@{every possible runtime value of the expression}@} while remaining {@{as specific as the language’s type hierarchy permits}@}. <!--SR:!2028-08-22,845,449!2028-07-13,802,440!2028-09-25,879,449!2028-04-27,755,435-->

#### type inference in generics

When {@{a generic function is invoked}@}, the compiler examines {@{the concrete arguments supplied at call site}@} and deduces {@{the appropriate type parameter automatically}@}. <!--SR:!2028-09-12,866,449!2028-11-06,918,449!2028-09-15,869,449-->

> [!example] __type inference in generics__
>
> Consider {@{the previously defined `singleton` factory}@}:
>
> ```Scala
> def singleton[T](elem: T): List[T] = Cons(elem, Nil)
> ```
>
> Instead of {@{explicitly naming the type argument}@}, a programmer can {@{simply write}@}:
>
> ```Scala
> val intList   = singleton(1)      // inferred as List[Int]
> val boolList  = singleton(true)   // inferred as List[Boolean]
> ```
>
> The compiler {@{infers `T` to be `Int` or `Boolean`}@} respectively by inspecting {@{the type of the argument}@}. <!--SR:!2028-06-02,787,440!2028-11-14,926,449!2028-09-11,862,449!2028-11-25,937,460!2028-11-08,920,460-->

The compiler {@{infers `T`}@} by inspecting {@{the type of the argument}@}. {@{This inference mechanism}@} {@{reduces verbosity and keeps code concise}@}, while still guaranteeing that {@{the resulting list's element type matches the supplied value}@}. In general, there are {@{many possible `T`}@} that {@{makes the generic function call type-checks}@}, and the compiler {@{chooses the most specific one}@}: <!--SR:!2027-10-08,582,415!2028-09-10,861,449!2028-05-21,776,440!2028-05-12,769,440!2028-07-01,790,440!fsrs,2029-09-23T00:00:00.000Z,1127,1126.76629501,1,2,9,0,0,2026-08-23T00:00:00.000Z!fsrs,2029-10-09T00:00:00.000Z,1140,1140.01978295,1,2,9,0,0,2026-08-26T00:00:00.000Z!fsrs,2029-10-09T00:00:00.000Z,1140,1140.01978295,1,2,9,0,0,2026-08-26T00:00:00.000Z-->

> [!example]
>
> In general, there are {@{many possible `T`}@} that {@{makes the generic function call type-checks}@}, and the compiler {@{chooses the most specific one}@}:
>
> ```Scala
> def left[T](left: T, right: T): T = left
> left(1, true)          // `T` inferred as `Int | Boolean` (union type)
> left(1, true: AnyVal)  // `T` inferred as `AnyVal`
> ```
>
> In {@{the first function call}@}, `T` is {@{inferred to be the union of `Int` and `Boolean`}@}. In {@{the second function call}@}, `T` is {@{inferred to be `AnyVal`}@}, which is {@{the _most specific_ common superclass of `Int` and `AnyVal`}@}. {@{The exact rules}@} are {@{complicated}@} and we {@{won't get into details here}@}. <!--SR:!fsrs,2029-07-29T00:00:00.000Z,1082,1082.41809579,1,2,9,0,0,2026-08-12T00:00:00.000Z!fsrs,2029-07-08T00:00:00.000Z,1065,1064.60339343,1,2,9,0,0,2026-08-08T00:00:00.000Z!fsrs,2029-08-15T00:00:00.000Z,1096,1095.75054195,1,2,9,0,0,2026-08-15T00:00:00.000Z!fsrs,2029-07-08T00:00:00.000Z,1065,1064.60339343,1,2,9,0,0,2026-08-08T00:00:00.000Z!fsrs,2029-08-31T00:00:00.000Z,1109,1109.05879859,1,2,9,0,0,2026-08-18T00:00:00.000Z!fsrs,2029-08-04T00:00:00.000Z,1087,1086.8649899,1,2,9,0,0,2026-08-13T00:00:00.000Z!fsrs,2029-08-26T00:00:00.000Z,1105,1104.62540439,1,2,9,0,0,2026-08-17T00:00:00.000Z!fsrs,2029-08-04T00:00:00.000Z,1087,1086.8649899,1,2,9,0,0,2026-08-13T00:00:00.000Z!fsrs,2029-08-15T00:00:00.000Z,1096,1095.75054195,1,2,9,0,0,2026-08-15T00:00:00.000Z!fsrs,2029-09-23T00:00:00.000Z,1127,1126.76629501,1,2,9,0,0,2026-08-23T00:00:00.000Z!fsrs,2029-09-28T00:00:00.000Z,1131,1131.18668078,1,2,9,0,0,2026-08-24T00:00:00.000Z-->

Inference is {@{not always possible}@}; if a function has {@{multiple polymorphic parameters whose types are interdependent}@} or if {@{no arguments provide enough information}@}, the programmer must {@{specify the type explicitly}@}. However, for {@{most common patterns—especially single-parameter generic functions}@}—the compiler can {@{resolve the type without assistance}@}. <!--SR:!2028-07-29,818,440!2028-10-14,898,449!2028-08-25,848,440!2028-08-21,844,449!2028-11-11,923,449!2028-10-01,885,449-->

Thus, {@{Scala's type inference}@} seamlessly blends with {@{its generics feature}@}, enabling {@{concise yet type-safe code}@}. <!--SR:!2028-08-28,851,449!2028-08-27,847,440!2028-08-31,854,449-->

### polymorphism

{@{_Polymorphism_}@} refers to the ability of {@{a function or data structure}@} to handle {@{values of multiple types while preserving type safety}@}. In {@{statically-typed languages}@} such as Scala, {@{the two principal forms}@} of polymorphism in this context are {@{__subtyping__ itself and __generics__, which provide parametric polymorphism}@}. Understanding {@{how these two interact}@} requires attention to {@{_bounds_ on type variables and to the _variance_ of type constructors}@}. <!--SR:!2028-11-15,927,449!2028-04-10,739,435!2028-08-09,829,449!2028-10-12,896,449!2028-11-02,917,449!2028-10-06,890,449!2028-11-13,925,449!2028-07-18,807,440-->

{@{Subtyping polymorphism}@} is realized when {@{a value of a subtype can be used wherever its supertype is expected}@}, as in treating {@{a `NonEmpty` set where an `IntSet` is required}@}. It captures {@{"is-a" relationships}@}. <!--SR:!2028-05-25,780,440!2028-04-15,744,435!2028-05-06,763,435!2028-11-17,929,449-->

{@{Generic classes and methods}@} achieve {@{parametric polymorphism}@}: {@{`def assertAllPos[S <: IntSet](s: S): S = ...`}@} accepts {@{any subtype of `IntSet`}@} and returns {@{the same concrete subtype}@}. {@{Generics (or type parameters)}@} allow us to write {@{code that works uniformly over any type within type bounds}@}. <!--SR:!2028-06-04,789,440!2028-10-02,883,449!2028-05-12,769,440!2028-09-20,874,449!2028-08-17,837,449!2028-09-09,863,449!2028-10-18,902,449-->

### type parameters

Defining {@{a separate class \(e.g. `IntList`, `BooleanList`, etc.\) hierarchy}@} for {@{each element type}@} is {@{impractical}@}. Scala solves this by allowing {@{__type parameters__}@}, written in {@{square brackets after the name of a function, a trait, or class}@}. {@{A type parameter}@} behaves like {@{an abstract type}@} that can be {@{instantiated with any concrete type when the class is used}@}. <!--SR:!2028-10-04,885,449!2028-10-25,909,449!2028-10-09,893,449!2028-09-25,879,449!2028-09-01,855,449!2028-11-11,923,449!2028-10-03,884,449!2028-06-06,791,440-->

By parameterising {@{both data structures and functions}@}, Scala achieves {@{full _type safety_ while remaining highly reusable}@}. <!--SR:!2028-07-09,801,440!2028-07-21,810,440-->

#### generic types

By parameterising {@{both data structures and functions}@}, Scala achieves {@{full _type safety_ while remaining highly reusable}@}. {@{The same `List`}@} trait can represent {@{sequences of integers, booleans, user-defined classes, or even nested lists}@}, all without {@{duplicating code}@}. <!--SR:!2028-07-08,800,440!2028-08-26,846,440!2028-09-20,874,449!2028-08-12,832,449!2028-10-29,912,449-->

> [!example] __`List[T]` definition__
>
> ```Scala
> package ppl3
>
> trait List[T] {
>   def isEmpty: Boolean
>   def head: T
>   def tail: List[T]
> }
>
> class Cons[T](val head: T, val tail: List[T]) extends List[T] {
>   def isEmpty = false
> }
>
> class Nil[T] extends List[T] {
>   def isEmpty = true
>   def head = throw new NoSuchElementException("Nil.head")
>   def tail = throw new NoSuchElementException("Nil.tail")
> }
> ```
>
> Here {@{`T`}@} represents {@{the element type}@}. {@{The concrete subclasses `Cons` and `Nil`}@} are {@{parameterised in exactly the same way}@}, ensuring that {@{a `Cons[Int]` can only be paired with another `List[Int]`}@}, and likewise for {@{any other type}@}. <!--SR:!2028-09-28,879,449!2028-07-19,811,440!2028-10-16,900,449!2028-11-18,930,449!2028-08-21,844,449!2028-07-11,800,440-->

#### generic functions

{@{Functions}@} may also be {@{generic}@} by declaring {@{type parameters in parentheses after the function name}@}: <!--SR:!2028-07-22,811,440!2028-05-30,785,440!2028-05-27,780,435-->

> [!example] __generic function__
>
> {@{Functions}@} may also be {@{generic}@} by declaring {@{type parameters in parentheses after the function name}@}:
>
> ```Scala
> def singleton[T](elem: T): List[T] = Cons(elem, Nil)
> ```
<!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

{@{This factory method}@} constructs {@{a single-element list}@} regardless of {@{the element's concrete type}@}. Its usage can be {@{explicit}@}: <!--SR:!2028-09-17,868,449!2028-10-30,914,449!2028-06-06,791,440!2028-09-26,877,449-->

> [!example] __using generic functions__
>
> Its usage can be {@{explicit}@}:
>
> ```Scala
> val intList   = singleton[Int](1)      // List[Int]
> val boolList  = singleton[Boolean](true) // List[Boolean]
> ```
>
> {@{The compiler}@} infers {@{the appropriate type parameter in most cases}@}, but it can be {@{supplied explicitly when desired}@}. <!--SR:!2028-10-23,907,449!2028-12-10,952,460!2028-11-29,941,460!2028-10-07,891,460-->

{@{The compiler}@} infers {@{the appropriate type parameter in most cases}@}, but it can be {@{supplied explicitly when desired}@}. <!--SR:!2028-07-09,798,440!2028-10-04,888,449!2028-07-02,791,440-->

#### type bounds

{@{_Upper bounds_ `<:`}@} constrain {@{a type variable to be a subtype of some type}@}: {@{`[S <: IntSet]`}@}. Conversely, {@{_lower bounds_ `>:` \(_not_ `:>`\)}@} restrict the variable to be {@{a supertype of a given type: `[S >: NonEmpty]`}@}. {@{Mixed bounds}@} {@{combine both}@}, e.g. {@{`[S >: NonEmpty <: IntSet]` \(first _lower_ bound then _upper_ bound\)}@}, which narrows `S` to {@{any type between `NonEmpty` and `IntSet`}@}. These bounds are crucial when we want the compiler to {@{infer the most precise return type or to enforce safe substitutions}@}. <!--SR:!2028-07-07,796,440!2028-06-10,794,440!2028-10-15,899,449!2028-11-06,918,449!2028-11-04,919,449!2028-09-22,876,449!2028-11-19,931,449!2028-10-01,882,449!2028-09-30,881,449!2028-04-24,753,435-->

> [!example] __upper bound__
>
> Example of {@{an upper-bounded generic method}@}:
>
> ```Scala
> def assertAllPos[S <: IntSet](s: S): S = if (s.isPositive) s else throw new IllegalArgumentException
> ```
>
> Here {@{`S`}@} can be {@{any concrete subclass of `IntSet`}@}, and the method returns {@{exactly that same subclass}@}. <!--SR:!2028-09-14,868,449!2028-10-06,887,449!2028-10-23,907,449!2028-07-15,807,440-->

#### variance

Scala lets us annotate {@{variance explicitly}@}: <!--SR:!2028-10-24,905,449-->

> [!example] __variance syntax__
>
> Scala lets us annotate variance explicitly:
>
> ```Scala
> class C[+A]  // covariant
> class D[-A]  // contravariant
> class E[A]   // invariant
> ```

{@{A type constructor `C[T]`}@} is {@{_covariant_ (`+T`)}@} if, for {@{all types `A <: B`, we have `C[A] <: C[B]`}@}. This mirrors the intuitive idea that {@{a collection of more specific elements}@} is also {@{a collection of more general ones}@}. For instance, given {@{`NonEmpty <: IntSet`}@}, covariance would imply {@{`List[NonEmpty] <: List[IntSet]`}@}. Covariance is safe for {@{immutable collections where elements are never mutated after construction}@}. It is unsafe for {@{mutable collections that allow element updates}@}. <!--SR:!2028-08-19,842,449!2028-10-26,907,449!2028-10-01,885,449!2028-09-11,865,449!2028-10-13,897,449!2028-06-06,790,440!2028-10-07,891,449!2028-11-03,918,449!2028-08-26,849,449-->

{@{A type constructor `D[T]`}@} is {@{_contravariant_ (`-T`)}@} if {@{for all types `A <: B`, we have `D[B] <: D[A]` \(note `A` and `B` are reversed\)}@}. This is less intuitive but arises naturally in {@{function types and certain consumer roles}@}. For example, a {@{comparator that can compare any `IntSet`}@} can also compare {@{specifically `NonEmpty` sets}@}, hence {@{`Comparator[IntSet] <: Comparator[NonEmpty]`}@}. Contravariance is safe for {@{types that only consume values of type `T` (e.g., function parameters)}@}. It is unsafe for {@{types that produce values of type `T`}@}. <!--SR:!2028-08-17,840,449!2028-08-29,849,449!2028-06-02,787,440!2028-06-03,788,440!2028-10-24,908,449!2028-11-20,932,449!2028-02-29,698,420!2028-10-16,900,449!2028-06-09,793,440-->

{@{A type constructor `E[T]`}@} is {@{_invariant_ (no prefix)}@} if {@{neither covariance nor contravariance holds}@}. This is {@{the default}@} and safest choice when {@{neither relationship is appropriate}@}. Invariance is common for {@{mutable collections that both produce and consume elements}@}, as {@{mixing subtypes and supertypes}@} could lead to {@{type errors}@}. For {@{a bad example}@}, see {@{Java arrays \(not Scala arrays\), which are covariant but _inappropriately_ so}@}. <!--SR:!2028-11-08,920,449!2028-09-05,859,449!2028-04-27,755,435!2028-04-20,748,435!2028-08-29,852,440!2028-05-14,770,440!2028-11-14,926,449!2028-08-11,834,449!2028-04-12,741,435!2028-09-15,866,449-->

##### variance pitfalls

{@{Java arrays}@} are {@{covariant (`NonEmpty[] <: IntSet[]`)}@}, but this leads to {@{runtime type-errors}@}: <!--SR:!2028-11-09,921,449!2028-06-07,791,440!2028-05-07,764,440-->

> [!example] __bad covariant Java arrays__
>
> {@{Java arrays}@} are {@{covariant (`NonEmpty[] <: IntSet[]`)}@}, but this leads to {@{runtime type-errors}@}:
>
> ```Java
> NonEmpty[] a = new NonEmpty[]{new NonEmpty()};
> IntSet[] b = a;
> b[0] = new Empty();   // compile-time OK, but fails at run time
> ```
<!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

##### variance checks

The compiler enforces {@{_variance checks_}@}: {@{a covariant type parameter}@} may {@{only appear in output positions (method return types)}@}, while {@{a contravariant one}@} may {@{only appear in input positions}@}. If a method {@{violates this rule}@}, the definition is {@{rejected}@}. <!--SR:!2028-09-20,871,449!2028-09-08,862,449!2028-06-30,789,440!2028-10-01,882,449!2028-06-03,788,440!2028-08-10,830,435!2028-08-23,846,449-->

To {@{understand this intuitively}@}, consider {@{the Liskov Substitution Principle (LSP)}@}, which states that {@{subtypes must be substitutable for their supertypes}@}: if {@{`A <: B`}@}, then {@{any program using an object of type `B`}@} should work {@{correctly when an object of type `A` is supplied}@}. Variance checks ensure that {@{this principle is upheld}@}. <!--SR:!2028-06-03,788,440!2028-06-01,786,440!2028-11-06,918,449!2028-10-07,891,449!2028-09-01,855,449!2028-05-17,773,440!2028-09-21,875,449-->

Consider {@{covariance}@}: if {@{`C[+T]` is covariant}@}, then {@{`C[A] <: C[B]` for `A <: B`}@}. If `C[T]` had {@{a method that accepted a parameter of type `T`}@}, then `C[A]` would have {@{a method that accepts an `A`}@}. However, since {@{`A <: B`}@}, this method could be {@{called with a `B`}@}, which violates the expectation that {@{`C[A]` only works with `A`}@}. Thus, allowing {@{covariant types to appear in input positions}@} would {@{break substitutability}@}. <!--SR:!2028-08-26,846,449!2028-07-12,804,440!2028-09-24,878,449!2028-08-18,841,449!2028-07-19,808,440!2028-08-16,836,449!2028-09-13,867,449!2028-10-18,902,449!2028-11-13,925,449!2028-09-27,878,449-->

Consider {@{contravariance}@}: if {@{`C[-T]` is contravariant}@}, then {@{`C[B] <: C[A]` for `A <: B`}@}. If `C[T]` had {@{a method that returns a `T`}@}, then `C[B]` would have {@{a method that returns a `B`}@}. However, since {@{`A <: B`}@}, this method could be {@{expected to return an `A`}@}, which violates the expectation that {@{`C[B]` only produces `B`}@}. Thus, allowing {@{contravariant types to appear in output positions}@} would also {@{break substitutability}@}. <!--SR:!2028-11-21,933,449!2028-04-20,749,435!2027-10-12,585,415!2028-10-16,900,449!2027-10-06,551,415!2028-09-06,860,449!2028-06-08,792,440!2028-08-18,841,449!2028-04-28,756,435!2028-06-28,790,435-->

To check {@{variance in a class _definition_ `A` in general}@}, consider {@{the _possible variance_ a _type_ can have}@}. It can be {@{either invariant, covariant, or contravariant}@}. <!--SR:!fsrs,2029-10-04T00:00:00.000Z,1136,1135.60456823,1,2,9,0,0,2026-08-25T00:00:00.000Z!fsrs,2029-09-28T00:00:00.000Z,1131,1131.18668078,1,2,9,0,0,2026-08-24T00:00:00.000Z!fsrs,2029-07-19T00:00:00.000Z,1074,1073.51625872,1,2,9,0,0,2026-08-10T00:00:00.000Z-->

{@{The types of `val`s in a class}@} \(and {@{method `def`s}@} are considered as {@{`val`s of the function type}@}\) are {@{covariant}@}. Then, {@{recursively evaluate the variance}@} of {@{the _inner types_ in types with type parameters}@}, e.g. {@{`T[X]`}@} where {@{`T[X]` has a known variance}@} and {@{the variance of `X` needs to be evaluated}@}. \(Note that {@{function types such as `X => Y`}@} are considered as {@{`Function1[X, Y]`}@}, so they are also {@{types with type parameters}@}.\) To {@{evaluate `X`}@}, inspect {@{the variance of the type parameter in the _definition_ of `T`}@}. If {@{`U` is invariant \(`U`\)}@}, then {@{`X` is invariant}@}. If {@{`U` is covariant \(`+U`\)}@}, then {@{`X` has the _same_ variance as `T[X]`}@}. If {@{`U` is contravariant \(`-U`\)}@}, then {@{`X` has the _opposite_ variance as `T[X]`}@}. {@{Recursively repeat this process}@} until {@{there are no more unevaluated inner types}@}. <!--SR:!fsrs,2029-10-14T00:00:00.000Z,1144,1144.43252945,1,2,9,0,0,2026-08-27T00:00:00.000Z!fsrs,2029-07-13T00:00:00.000Z,1069,1069.06119094,1,2,9,0,0,2026-08-09T00:00:00.000Z!fsrs,2029-09-05T00:00:00.000Z,1113,1113.48961531,1,2,9,0,0,2026-08-19T00:00:00.000Z!fsrs,2029-08-31T00:00:00.000Z,1109,1109.05879859,1,2,9,0,0,2026-08-18T00:00:00.000Z!fsrs,2029-08-31T00:00:00.000Z,1109,1109.05879859,1,2,9,0,0,2026-08-18T00:00:00.000Z!fsrs,2029-07-02T00:00:00.000Z,1060,1060.1427594,1,2,9,0,0,2026-08-07T00:00:00.000Z!fsrs,2029-08-20T00:00:00.000Z,1100,1100.1893241,1,2,9,0,0,2026-08-16T00:00:00.000Z!fsrs,2029-10-20T00:00:00.000Z,1149,1148.84272749,1,2,9,0,0,2026-08-28T00:00:00.000Z!fsrs,2029-10-14T00:00:00.000Z,1144,1144.43252945,1,2,9,0,0,2026-08-27T00:00:00.000Z!fsrs,2029-08-09T00:00:00.000Z,1091,1091.30913321,1,2,9,0,0,2026-08-14T00:00:00.000Z!fsrs,2029-08-09T00:00:00.000Z,1091,1091.30913321,1,2,9,0,0,2026-08-14T00:00:00.000Z!fsrs,2029-10-31T00:00:00.000Z,1158,1157.65563205,1,2,9,0,0,2026-08-30T00:00:00.000Z!fsrs,2029-07-13T00:00:00.000Z,1069,1069.06119094,1,2,9,0,0,2026-08-09T00:00:00.000Z!fsrs,2029-10-14T00:00:00.000Z,1144,1144.43252945,1,2,9,0,0,2026-08-27T00:00:00.000Z!fsrs,2029-08-15T00:00:00.000Z,1096,1095.75054195,1,2,9,0,0,2026-08-15T00:00:00.000Z!fsrs,2029-08-04T00:00:00.000Z,1087,1086.8649899,1,2,9,0,0,2026-08-13T00:00:00.000Z!fsrs,2029-07-08T00:00:00.000Z,1065,1064.60339343,1,2,9,0,0,2026-08-08T00:00:00.000Z!fsrs,2029-07-19T00:00:00.000Z,1074,1073.51625872,1,2,9,0,0,2026-08-10T00:00:00.000Z!fsrs,2029-07-13T00:00:00.000Z,1069,1069.06119094,1,2,9,0,0,2026-08-09T00:00:00.000Z!fsrs,2029-09-06T00:00:00.000Z,1113,1113.48961531,1,2,9,0,0,2026-08-20T00:00:00.000Z!fsrs,2029-07-02T00:00:00.000Z,1060,1060.1427594,1,2,9,0,0,2026-08-07T00:00:00.000Z!fsrs,2029-10-04T00:00:00.000Z,1136,1135.60456823,1,2,9,0,0,2026-08-25T00:00:00.000Z-->

Finally, compare {@{the _possible variance_ a _type_ can have versus its _actual variance_}@}. For {@{types that are not type parameters of `A`}@}, we can {@{simply ignore them}@}. For {@{types that are type parameters of `A`}@}, check if {@{the type parameter variance is compatible with the possible variance}@}: {@{_possibly_ invariant type}@} is compatible with {@{invariant type parameters}@}, {@{_possibly_ covariant type}@} is compatible with {@{invariant or covariant type parameters}@}, and {@{_possibly_ contravariant type}@} is compatible with {@{invariant or contravariant type parameters}@}. <!--SR:!2028-07-27,804,475!fsrs,2029-08-20T00:00:00.000Z,1100,1100.1893241,1,2,9,0,0,2026-08-16T00:00:00.000Z!fsrs,2029-07-02T00:00:00.000Z,1060,1060.1427594,1,2,9,0,0,2026-08-07T00:00:00.000Z!fsrs,2029-07-13T00:00:00.000Z,1069,1069.06119094,1,2,9,0,0,2026-08-09T00:00:00.000Z!fsrs,2029-07-29T00:00:00.000Z,1082,1082.41809579,1,2,9,0,0,2026-08-12T00:00:00.000Z!fsrs,2029-08-04T00:00:00.000Z,1087,1086.8649899,1,2,9,0,0,2026-08-13T00:00:00.000Z!fsrs,2029-09-12T00:00:00.000Z,1118,1117.91777774,1,2,9,0,0,2026-08-21T00:00:00.000Z!fsrs,2029-10-04T00:00:00.000Z,1136,1135.60456823,1,2,9,0,0,2026-08-25T00:00:00.000Z!fsrs,2029-08-26T00:00:00.000Z,1105,1104.62540439,1,2,9,0,0,2026-08-17T00:00:00.000Z!fsrs,2029-09-05T00:00:00.000Z,1113,1113.48961531,1,2,9,0,0,2026-08-19T00:00:00.000Z!fsrs,2029-08-09T00:00:00.000Z,1091,1091.30913321,1,2,9,0,0,2026-08-14T00:00:00.000Z-->

> [!example] __variance check__
>
> Consider {@{the following class definition}@}:
>
> ```Scala
> class A[T, +U, -V]:
>   val a1: T = ???                      // `T`; possible: covariant, actual: invariant
>   val a2: U = ???                      // `U`; possible: covariant, actual: covariant
>   // val a3: V = ???                   // `V`; possible: covariant, actual: contravariant
>   val b1: T => Unit = ???              // `T`; possible: contravariant, actual: invariant
>   // val b2: U => Unit = ???           // `U`; possible: contravariant, actual: invariant
>   val b3: V => Unit = ???              // `V`; possible: contravariant, actual: invariant
>   def c1(in: T): Unit = ???            // same reasoning as `b1`
>   // def c2(in: U): Unit = ???         // same reasoning as `b2`
>   def c3(in: V): Unit = ???            // same reasoning as `b3`
>   val d1: A[T, U, V] = ???             // interesting...
>   val d2: A[T, V, U] => Unit = ???     // interesting...
>   // val d3: A[T, U, V] => Unit = ???  // interesting...
> ```
>
> {@{Commented out code}@} {@{fails to compile}@}. Try to {@{run the above algorithm}@} on this code. <!--SR:!fsrs,2029-09-06T00:00:00.000Z,1113,1113.48961531,1,2,9,0,0,2026-08-20T00:00:00.000Z!fsrs,2028-06-14T00:00:00.000Z,673,672.96957377,1,2,9,0,0,2026-08-11T00:00:00.000Z!fsrs,2029-09-12T00:00:00.000Z,1118,1117.91777774,1,2,9,0,0,2026-08-21T00:00:00.000Z!fsrs,2029-07-13T00:00:00.000Z,1069,1069.06119094,1,2,9,0,0,2026-08-09T00:00:00.000Z-->

By enforcing {@{these variance checks}@}, the compiler ensures that {@{the LSP is maintained}@}, preserving {@{type safety and preventing runtime` errors}@}. <!--SR:!2028-10-04,888,449!2028-11-16,928,449!2028-06-26,788,440-->

##### variance and inheritance

{@{The following}@} illustrates {@{how variance behaves}@} when {@{inheriting a generic trait}@} and when using {@{concrete classes that declare different variance annotations}@} on {@{their own type parameters}@}. Consider {@{the following class hierarchy}@}: <!--SR:!2028-10-23,904,460!2028-12-23,964,460!2029-01-09,977,460!2027-07-09,480,420!2028-10-17,898,460!fsrs,2029-07-19T00:00:00.000Z,1074,1073.51625872,1,2,9,0,0,2026-08-10T00:00:00.000Z-->

> [!example] __hierarchy__
>
> {@{The following}@} illustrates {@{how variance behaves}@} when {@{inheriting a generic trait}@} and when using {@{concrete classes that declare different variance annotations}@} on {@{their own type parameters}@}. Consider {@{the following class hierarchy}@}:
>
> ```Scala
> trait Parent[+T]                                              // covariant in T
> case class ChildInvariant[T](v: T)         extends Parent[T]
> case class ChildCovariant[+T](v: T)        extends Parent[T]
> // case class ChildContravariant[-T](v: T) extends Parent[T]  // ❌ compilation error
> ```
<!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

We see:

- `Parent[+T]` ::@:: is declared covariant (`+T`). Because `Parent` is covariant, any subtype of `Parent[S]` may be used where a `Parent[T]` is expected provided that `S <: T`. <!--SR:!2028-11-15,927,460!2029-01-01,969,460-->
- `ChildInvariant[T]` ::@:: declares its type parameter `T` _invariant_ (no annotation), passed to but distinct from the covariant type parameter `T` of `Parent`. <!--SR:!2028-10-04,885,460!2028-11-27,939,460-->
- `ChildCovariant[+T]` ::@:: declares its type parameter `T` as _covariant_, passed to but distinct from the covariant type parameter `T` of `Parent`. <!--SR:!2028-11-18,933,460!2028-12-20,961,460-->
- `ChildContravariant[-T]` ::@:: causes compilation error, as `T` is passed to the covariant type parameter `T` of `Parent`. <!--SR:!2027-07-04,477,420!2028-11-20,932,460-->

Consider assigning {@{concrete instances of subclasses}@} to {@{a covariant parent}@}: <!--SR:!2028-11-24,936,460!2028-12-08,950,460-->

> [!example] __assigning concrete instances of subclasses to a covariant parent__
>
> Consider assigning {@{concrete instances of subclasses}@} to {@{a covariant parent}@}:
>
> ```Scala
> // without explicit type arguments – the compiler infers them
> val p1: Parent[Any] = ChildInvariant(1)
> val p2: Parent[Any] = ChildCovariant(1)
> // with explicit type arguments
> val q1: Parent[Any] = ChildInvariant[Int](1)
> val q2: Parent[Any] = ChildCovariant[Int](1)
> ```
>
> {@{All assignments}@} {@{compile}@}. <!--SR:!2028-11-22,937,460!2028-11-23,938,460!2028-12-13,955,460!2028-11-20,935,460-->

{@{All assignments}@} {@{compile}@}. Because {@{`Parent` is covariant}@}, {@{a `ChildInvariant[T]` or `ChildCovariant[T]`}@} can be treated as {@{a `Parent[U]` whenever `T <: U`}@}. {@{The variance of the _child_'s own type parameter}@} does not {@{affect this relationship}@}. <!--SR:!2028-12-22,963,460!2028-10-25,909,460!2029-01-02,970,460!2028-11-16,931,460!2029-01-03,971,460!2028-11-15,927,460!2028-12-24,965,460-->

Consider assigning {@{concrete instances of subclasses}@} to {@{itself}@}: <!--SR:!2028-10-22,903,460!2028-11-11,926,460-->

> [!example] __assigning concrete instances of subclasses to itself__
>
> Consider assigning {@{concrete instances of subclasses}@} to {@{itself}@}:
>
> ```Scala
> // no explicit type arguments – inference again
> val ci1: ChildInvariant[Any] = ChildInvariant(1)
> val cc1: ChildCovariant[Any] = ChildCovariant(1)
> // explicit type arguments
> val ci2: ChildInvariant[Any] = ChildInvariant[Int](1)  // ❌ compilation error
> val cc2: ChildCovariant[Any] = ChildCovariant[Int](1)  // ✔ compiles
> ```
>
> {@{The compiler}@} rejects {@{the second last line}@}:
>
> ```text
> type mismatch;
>  found   : ChildInvariant[Int]
>  required: ChildInvariant[Any]
> Note: Int <: Any, but class ChildInvariant is invariant in type T.
> You may wish to define T as +T instead. (SLS 4.5)
> ```
<!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

{@{The compiler}@} rejects {@{the second last line}@}. {@{`ChildInvariant`}@} is {@{invariant in its own `T`}@}; therefore {@{`ChildInvariant[Int]`}@} is {@{_not_ a subtype of `ChildInvariant[Any]`}@}. In contrast, because {@{`ChildCovariant`}@} is {@{covariant in its own `T`}@}, {@{the assignment}@} follows {@{the same rule as with `Parent`}@}. <!--SR:!2028-11-09,924,460!2028-11-24,939,460!2028-12-12,954,460!2028-10-19,903,460!2028-12-27,964,460!2028-10-10,891,460!2029-01-07,975,460!2028-11-24,936,460!2028-10-31,912,460!2028-12-29,966,460-->

Attempting to {@{declare a contravariant child}@} results in {@{a compilation error}@}: <!--SR:!2028-12-19,960,460!2028-12-31,968,460-->

> [!example] __declaring a contravariant child__
>
> Attempting to {@{declare a contravariant child}@}:
>
> ```Scala
> case class ChildContravariant[-T](v: T) extends Parent[T]
> ```
>
> results in {@{a compilation error}@}:
>
> ```text
> contravariant type T occurs in covariant position in type [-T]AnyRef
> ```
<!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

{@{The problem}@} is that {@{the `Parent` trait}@} declares {@{its own type parameter as _covariant_ (`+T`)}@}. {@{A child class}@} cannot make {@{the same type parameter contravariant}@} because that would place {@{a contravariant occurrence in a covariant context}@}, violating {@{Scala's variance safety rules}@}. To intuitively see this, if {@{contravariance were allowed here}@}, then {@{`ChildContravariant[Any] <: ChildContravariant[Int] <: Parent[Int]`}@}, implying {@{`ChildContravariant[Any] <: Parent[Int]`}@} which is {@{forbidden as `Any >: Int`}@}. The same holds for {@{a covariant occurrence \(child type parameter\) in a contravariant context \(parent type parameter\)}@}. <!--SR:!2028-10-12,896,460!2029-01-05,973,460!2028-11-19,934,460!2028-12-09,951,460!2028-12-28,965,460!2028-12-31,968,460!2028-11-28,940,460!2028-11-10,925,460!2028-12-14,956,460!2028-12-18,959,460!2028-12-30,967,460!2028-12-15,957,460-->

To {@{summarize}@}: \(annotation: 3 items: {@{variance of supertype, variance of subtype, opposite variances}@}\) <!--SR:!2028-11-22,934,460!2028-10-04,888,460-->

- variance of supertype ::@:: Subclass variance does not alter the variance of its supertype when assigning to the superclass type. <!--SR:!2028-10-11,895,460!2028-10-26,907,460-->
- variance of subtype ::@:: Subtyping of subclass instances depends on the subclass's own variance annotation; invariant subclasses forbid widening assignments, while covariant ones permit them. <!--SR:!2028-11-25,940,460!2028-10-15,896,460-->
- opposite variances ::@:: Contravariance cannot be combined with a covariant position \(and vice versa for covariance\) in the same class hierarchy, as the language forbids it to maintain type-soundness. <!--SR:!2028-10-28,909,460!2028-12-25,966,460-->

## classes

To declare {@{a class}@}, use the keyword {@{`class`}@}. Conceptually, classes represent {@{a data type}@}. A class has {@{a constructor}@}, which {@{creates instances or objects of that class}@}. When defining a class, {@{two entities}@} are created: {@{the type and its constructor}@}, both of which have {@{the same name}@}. This is {@{okay}@} since they are in {@{different _namespaces_ \(type namespace and value namespace, respectively\)}@}. The correct entity will be chosen depending on {@{the use context}@}. <!--SR:!2027-05-19,478,390!2027-05-24,480,390!2027-07-02,515,399!2027-07-20,531,399!2027-06-17,501,399!2027-07-09,521,399!2027-05-01,460,390!2027-06-24,508,399!2027-05-06,465,390!2027-05-10,469,390!2027-07-18,529,399-->

The class concept in Scala is more alike to {@{a function but with exposed names and a fixed return value and type}@}. Indeed, {@{the constructor of a class}@} is represented using {@{a function-like syntax}@}: {@{parameter lists}@} are used, e.g. {@{`class T(a: A, ..., z: Z): <expr>`, `class T(a: A, ..., z: Z): { <expr> }`, etc.}@} It even supports {@{call-by-name arguments}@} and {@{[multiple parameter lists](#multiple%20parameter%20lists)}@}, e.g. {@{`class T(a: A)(b: B)...(z: Z): <expr>`, `class T(a: A)(b: B)...(z: Z): { <expr> }`, etc.}@} Its body can contain {@{any expression you can put in a function}@}. When {@{the constructor is run}@}, the expressions in the body are {@{run as if it is in a function from top to bottom}@}. The major differences are {@{any names _directly_ under the class are exposed via the object}@} unless {@{you use the `private` keyword}@}; and {@{the return value and type is always the constructed object and class itself respectively}@}, instead of {@{the last expression}@}. Thus, {@{the _substitution model_}@} can be used for {@{classes without _side effects_}@} as well when {@{reasoning about their execution}@}. <!--SR:!fsrs,2030-10-15T00:00:00.000Z,1465,1464.71464173,1,2,9,0,0,2026-10-11T00:00:00.000Z!2027-05-18,477,390!2027-07-12,524,399!2027-06-27,511,399!fsrs,2030-11-11T00:00:00.000Z,1486,1485.95975269,1,2,9,0,0,2026-10-17T00:00:00.000Z!2027-06-21,505,399!2027-04-25,454,390!fsrs,2030-11-28T00:00:00.000Z,1499,1498.68542159,1,2,9,0,0,2026-10-21T00:00:00.000Z!2027-06-20,504,399!2027-07-08,520,399!2027-05-01,460,390!fsrs,2030-10-31T00:00:00.000Z,1477,1477.46715622,1,2,9,0,0,2026-10-15T00:00:00.000Z!2027-05-13,472,390!2027-06-14,498,399!2027-05-16,475,390!2027-05-27,483,390!2027-06-20,504,399!2028-03-15,729,421-->

Thus, {@{names _directly_ under the class}@} are called {@{_members_}@}. {@{Names associated with values}@} are called {@{_data_}@}. {@{Names associated with functions}@} are called {@{_methods_}@}. The keyword {@{`private`}@} is used to {@{hide names directly under the class}@}. From {@{the user of the class}@}, {@{`private` members do not exist}@}, so we can {@{change, add, or remove them}@} without {@{affecting the user}@}. This is {@{one of the advantage}@} of {@{_data abstraction_}@}. <!--SR:!2027-05-24,480,390!2027-07-13,525,399!2027-06-15,499,399!2027-05-02,461,390!fsrs,2030-10-09T00:00:00.000Z,1460,1460.46026267,1,2,9,0,0,2026-10-10T00:00:00.000Z!2027-06-12,496,399!2027-06-30,513,399!2027-05-15,474,390!2027-07-06,519,399!2027-06-23,507,399!2027-05-22,478,390!2027-06-18,502,399!2027-07-18,529,399!2027-05-18,477,390-->

To {@{construct a class}@}, simply {@{call it like a function, e.g. `T()`}@} or {@{prepend the optional `new`, e.g. `new T()`}@}. `new` is {@{mandatory when there is another non-type entity in the same value namespace}@}, e.g. {@{function of the same name}@}. <!--SR:!2027-06-06,493,399!2027-06-23,507,399!2027-06-05,492,399!fsrs,2030-09-17T00:00:00.000Z,1443,1443.42418977,1,2,9,0,0,2026-10-05T00:00:00.000Z!2028-02-15,706,421-->

To {@{access a member \(data or method\) of an object of a class}@}, use the syntax {@{`<instance>.<member name>`}@}, e.g. {@{`a.b`, `a.c()`, etc.}@} <!--SR:!2027-05-09,468,390!2027-07-03,516,399!2027-05-25,481,390-->

To {@{refer to the current object inside the class expression}@}, use {@{the keyword `this`}@}. When {@{referring to a member of the current object}@}, `this` {@{can be omitted when unambiguous}@}. Ambiguous cases include a method having {@{a parameter of the same name as a data member}@}. `this` is also used to {@{call other constructors of the current class and define auxiliary constructors}@}. <!--SR:!2027-07-14,526,399!2027-05-04,463,390!2027-07-11,523,399!2027-05-01,460,390!2027-07-01,514,399!2027-07-17,527,399-->

{@{Auxiliary constructors}@} provide {@{other ways to construct the same type apart from the \(primary\) constructor}@}. To {@{define auxiliary constructor}@}, add {@{a method but with the name `this`}@}. Its body expression should {@{start with `this(...)`, which calls either the primary constructor or other auxiliary constructors}@}. Then the rest can be {@{any expression valid in a function body}@}. <!--SR:!2027-07-05,518,399!2027-05-04,463,390!2027-06-20,504,399!2027-07-09,521,399!2027-07-07,520,399!2027-07-14,525,399-->

### abstract classes

In Scala, {@{an _abstract class_}@} serves as {@{a partial blueprint for concrete subclasses}@}. It can declare {@{methods and fields}@} that are {@{either fully implemented or left unimplemented \(abstract\)}@}. {@{The latter}@} are called {@{_abstract members_}@}; they must be {@{supplied by any non-abstract subclass}@} before {@{objects of that type can be instantiated}@}. <!--SR:!2028-10-08,892,449!2028-10-27,908,449!2028-05-31,785,440!2028-07-20,812,440!2028-10-28,909,449!2028-11-04,919,449!2028-09-23,874,449!2028-04-11,740,435-->

> [!example] __`IntSet` definition__
>
> {@{A <!-- classic --> illustration}@} is {@{the design of an integer set abstraction}@}:
>
> ```Scala
> abstract class IntSet {
>   def incl(x: Int): IntSet        // abstract member – no body provided
>   def contains(x: Int): Boolean   // abstract member – no body provided
> }
> ```
<!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

Here, {@{`IntSet`}@} declares {@{two operations—adding an element (`incl`) and testing membership (`contains`)}@}. Because {@{the class is marked `abstract`}@}, it {@{cannot be instantiated directly}@}; attempting to {@{write `new IntSet()`}@} would result in {@{a compile-time error}@}. <!--SR:!2028-07-12,804,435!2028-05-14,771,440!2028-07-17,809,440!2028-08-22,842,449!2028-02-16,688,420!2028-07-18,810,440-->

> [!example] __`EmptySet` definition__
>
> Instead, {@{concrete subclasses such as `EmptySet` or `NonemptySet`}@} must {@{provide concrete implementations of these methods}@}:
>
> ```Scala
> class EmptySet extends IntSet {
>   def incl(x: Int): IntSet = new NonemptySet(x, this)
>   def contains(x: Int): Boolean = false
> }
> ```
<!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

{@{Only after all abstract members have been implemented}@} does a class become {@{_concrete_ and eligible for instantiation}@}. Abstract classes thus enable {@{the definition of common interfaces}@} while enforcing that {@{subclasses supply the missing behavior}@}. <!--SR:!2028-05-30,785,440!2028-10-08,892,449!2028-10-17,901,449!2028-09-19,873,449-->

### inheritance

In Scala, {@{a _class extension_ (or inheritance)}@} allows {@{one class to inherit the members of another}@}. <!--SR:!2028-07-25,817,440!2028-09-03,857,449-->

> [!example] __`IntSet` case classes definition__
>
> When {@{implementing sets as binary trees}@}, we typically define {@{two concrete subclasses of an abstract `IntSet`}@}:
>
> ```Scala
> class Empty extends IntSet {
>   def contains(x: Int): Boolean = false
>   def incl(x: Int): IntSet       = NonEmpty(x, new Empty(), new Empty())
> }
> ```
>
> and
>
> ```Scala
> class NonEmpty(elem: Int, left: IntSet, right: IntSet) extends IntSet {
>   def contains(x: Int): Boolean =
>     if (x < elem) left.contains(x)
>     else if (x > elem) right.contains(x)
>     else true
>
>   def incl(x: Int): IntSet =
>     if (x < elem) NonEmpty(elem, left.incl(x), right)
>     else if (x > elem) NonEmpty(elem, left, right.incl(x))
>     else this
> }
> ```
<!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

{@{The two subclasses}@} model {@{the empty set and a non-empty node respectively}@}. {@{This inheritance hierarchy}@} ensures that {@{an instance of `Empty` or `NonEmpty`}@} can be used wherever {@{an `IntSet` is expected}@}. <!--SR:!2028-07-20,812,440!2028-10-27,908,449!2028-06-05,790,440!2028-08-21,844,449!2028-09-04,858,449-->

Because they are {@{immutable}@}, the operations {@{share structure}@}: {@{inserting an element}@} returns {@{a new tree that reuses unchanged sub-trees (`left` or `right`)}@} rather than {@{copying them}@}. <!--SR:!2028-07-03,792,440!2028-10-29,910,449!2028-06-12,796,440!2028-05-08,765,440!2028-11-12,924,449-->

Some terminology:

- __Superclass / Base class__ ::@:: – The class from which another inherits. <p> _Example:_ `IntSet` is the superclass of both `Empty` and `NonEmpty`. <!--SR:!2028-09-13,867,449!2028-04-29,757,435-->
- __Subclass / Derived class__ ::@:: – A class that extends a superclass. <p> _Example:_ `Empty` and `NonEmpty` are subclasses of `IntSet`. <!--SR:!2028-07-23,812,440!2028-04-13,742,435-->
- __Base classes of a class__ ::@:: – All superclasses, direct or indirect. <p> _Example:_ For `NonEmpty`, the base classes are `IntSet` and Scala’s root `Object`. <!--SR:!2028-08-11,831,449!2028-10-27,911,449-->

When {@{a subclass does not specify a superclass explicitly}@}, Scala implicitly {@{extends `java.lang.Object`}@}. <!--SR:!2028-10-31,912,449!2028-10-06,890,449-->

{@{The concrete definitions of `contains` and `incl`}@} in {@{`Empty` and `NonEmpty`}@} provide {@{the required implementations for the abstract members}@} declared in {@{`IntSet`}@}. Scala also permits {@{_overriding_ an existing, non-abstract method}@}: <!--SR:!2028-10-08,892,449!2028-06-11,795,440!2028-10-08,889,449!2028-05-16,773,440!2028-07-19,808,440-->

> [!example] __overriding existing methods__
>
> Scala also permits {@{_overriding_ an existing, non-abstract method}@}:
>
> ```Scala
> abstract class Base {
>   def foo: Int = 1
> }
> class Sub extends Base {
>   override def foo: Int = 2   // redefines Base.foo
> }
> ```
<!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

{@{The keyword `override`}@} is {@{mandatory when redefining a concrete member \(but not implementing an abstract member\)}@}, ensuring that {@{accidental overrides are avoided}@}. {@{This mechanism}@} allows subclasses to {@{refine or replace behaviour defined in their superclasses}@} while still adhering to {@{the contract established by the abstract class}@}. <!--SR:!2028-09-01,852,449!2028-09-02,856,449!2028-10-05,886,449!2028-10-25,906,449!2028-07-06,798,440!2028-11-03,915,449-->

### value parameters

Scala's {@{constructor syntax}@} offers {@{a concise way to declare both __parameters__ and __immutable fields__ simultaneously}@}. <!--SR:!2028-10-15,896,449!2028-10-28,912,449-->

> [!example] __value parameters__
>
> In {@{the `Cons` class below}@}, {@{the keywords `val` preceding each parameter}@} create {@{read-only members}@}:
>
> ```Scala
> class Cons(val head: Int, val tail: IntList) extends IntList
> ```
>
> {@{This single line}@} expands into {@{a constructor that takes two arguments (`head`, `tail`)}@} and automatically generates {@{corresponding fields accessible from outside the class}@}. {@{The implicit code}@} generated by the compiler is {@{equivalent to writing}@}:
>
> ```Scala
> class Cons(_head: Int, _tail: IntList) extends IntList {
>   val head = _head
>   val tail = _tail
> }
> ```
>
> Here {@{`_head` and `_tail`}@} are merely {@{local names used only during construction}@}; they are {@{not exposed as public members}@}. By contrast, {@{omitting `val` (or `var`)}@} would {@{produce constructor parameters}@} that are {@{private to the primary constructor}@} and would not become {@{fields of the class}@}. <!--SR:!2028-09-13,864,449!2028-10-25,909,449!2028-09-14,868,449!2028-10-23,907,449!2028-10-21,905,449!2028-10-14,895,449!2028-09-16,867,449!2028-10-05,886,449!2028-07-17,806,440!2028-07-24,813,440!2028-09-12,866,449!2028-04-20,749,435!2028-04-14,743,435!2028-11-03,918,449!2028-05-15,772,440-->

{@{This shorthand}@} is a powerful feature for defining {@{simple data containers}@} such as {@{case classes or algebraic data types}@}, allowing developers to declare {@{immutable state in one concise expression}@}. <!--SR:!2028-09-22,876,449!2028-11-21,933,449!2028-11-14,926,449!2028-10-25,906,449-->

### case classes

In Scala {@{the idiomatic way to model heterogeneous data}@} is {@{through __case classes__}@}. {@{A case class definition}@} is identical to {@{a normal class}@} but is prefixed with the {@{keyword `case`}@}. For example: <!--SR:!2028-08-24,847,449!2028-10-12,896,449!2028-05-04,760,435!2028-05-24,779,440!2028-10-15,899,449-->

> [!example] __case classes__
>
> {@{A case class definition}@} is identical to {@{a normal class}@} but is prefixed with the {@{keyword `case`}@}. For example:
>
> ```Scala
> abstract class Expr
> case class Number(n: Int) extends Expr
> case class Sum(e1: Expr, e2: Expr) extends Expr
> ```
<!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

Unlike {@{ordinary classes}@}, {@{case classes}@} automatically generate {@{structural equality, hash codes, and most importantly pattern-matching support}@}. {@{The body of each case class}@} is {@{effectively empty}@}; {@{the constructor arguments}@} are treated as {@{immutable fields that can be extracted by patterns}@}. <!--SR:!2028-07-30,819,440!2028-07-24,813,440!2028-04-15,744,435!2028-07-02,791,440!2028-07-05,797,435!2028-09-29,880,449!2028-09-17,871,449-->

### enumerations

{@{Pure data structures}@} are those that {@{carry information without any associated behaviour}@}; they exist solely to be {@{composed, decomposed, and examined by other parts of a program}@}. In Scala, {@{__case classes__}@} provide {@{an elegant way to model such data}@}. {@{A typical hierarchy}@} for {@{arithmetic expressions}@} might be written as: <!--SR:!2028-06-05,790,440!2028-07-26,815,440!2028-04-19,747,435!2028-09-12,863,449!2028-10-03,887,449!2028-11-23,935,449!2028-10-02,886,449-->

> [!example] __`Expr` definition using case classes__
>
> {@{A typical hierarchy}@} for {@{arithmetic expressions}@} might be written as:
>
> ```Scala
> sealed abstract class Expr
> object Expr:
>   case class Var(s: String) extends Expr
>   case class Number(n: Int) extends Expr
>   case class Sum(e1: Expr, e2: Expr) extends Expr
>   case class Prod(e1: Expr, e2: Expr) extends Expr
> ```
<!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

By placing {@{the case classes inside a companion object (`Expr`)}@} we keep {@{the global namespace uncluttered}@}; construction then takes {@{the form `Expr.Number(1)` instead of a bare `Number(1)`}@}. {@{A convenient import (`import Expr.*`)}@} restores {@{the shorter syntax when desired}@}. Such structures are known as {@{__algebraic data types__ (ADTs)}@}, {@{a staple of functional programming}@} that combine {@{product and sum types}@} to describe {@{complex data in a concise, type-safe manner}@}. <!--SR:!2028-11-05,920,449!2028-09-19,870,449!2028-10-19,900,449!2028-07-10,802,440!2028-08-16,839,449!2028-10-09,890,449!2028-10-31,915,449!2028-09-26,880,449!2028-07-25,817,440-->

Scala's {@{__enumeration__ \(`enum`\) construct}@} offers {@{an even more compact notation for ADTs}@} whose variants do not {@{need to share a common superclass}@}. {@{The expression hierarchy}@} for {@{arithmetic expressions above}@} can be rewritten as: <!--SR:!2028-05-23,779,440!2028-05-24,779,440!2027-09-30,576,415!2028-07-10,799,440!2028-05-16,773,440-->

> [!example] __`Expr` definition using enumerations__
>
> {@{The expression hierarchy}@} for {@{arithmetic expressions above}@} can be rewritten as:
>
> ```Scala
> enum Expr:
>   case Var(s: String)
>   case Number(n: Int)
>   case Sum(e1: Expr, e2: Expr)
>   case Prod(e1: Expr, e2: Expr)
> ```
<!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

The compiler expands {@{this into a sealed abstract class and companion object automatically}@}, eliminating {@{boilerplate}@}. Enums can be {@{used with pattern matching exactly as case classes}@}: <!--SR:!2028-07-14,806,440!2028-05-26,781,440!2028-09-29,883,449-->

> [!example] __enumerations in pattern matching__
>
> Enums can be {@{used with pattern matching exactly as case classes}@}:
>
> ```Scala
> def show(e: Expr): String = e match
>   case Expr.Var(x)     => x
>   case Expr.Number(n)  => n.toString
>   case Expr.Sum(a,b)   => s"${show(a)} + ${show(b)}"
>   case Expr.Prod(a,b)  => s"${showFactor(a)} * ${showFactor(b)}"
>
> def showFactor(e: Expr): String = e match
>   case _: Expr.Sum => s"(${show(e)})"
>   case _           => show(e)
> ```
<!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

For {@{simple, parameterless variants}@}, {@{enums}@} resemble {@{traditional enumerations}@}. For example: <!--SR:!2028-07-07,799,440!2028-10-01,885,449!2028-05-11,768,440-->

> [!example] __simple enumerations__
>
> For {@{simple, parameterless variants}@}, {@{enums}@} resemble {@{traditional enumerations}@}. For example:
>
> ```Scala
> enum Color:
>   case Red, Green, Blue
> ```
<!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

{@{Pattern matching}@} treats {@{these enumeration cases as constants}@} as {@{they start with capital letters}@}: <!--SR:!2028-08-20,840,449!2028-05-25,780,440!2028-09-07,861,449-->

> [!example] __simple enumerations in pattern matching__
>
> {@{Pattern matching}@} treats {@{these enumeration cases as constants}@} as {@{they start with capital letters}@}:
>
> ```Scala
> enum DayOfWeek:
>   case Monday, Tuesday, Wednesday, Thursday, Friday, Saturday, Sunday
>
> def isWeekend(day: DayOfWeek) = day match
>   case Saturday | Sunday => true
>   case _                 => false
> ```
<!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

Enums also support {@{parameters and methods}@}. {@{The `Direction` example}@} demonstrates {@{a parametric enum with four cardinal directions}@}, each {@{carrying an `(dx, dy)` offset}@}: <!--SR:!2028-06-29,788,440!2028-09-21,875,449!2028-11-10,922,449!2028-09-24,875,449-->

> [!example] __`Direction` definition__
>
> {@{The `Direction` example}@} demonstrates {@{a parametric enum with four cardinal directions}@}, each {@{carrying an `(dx, dy)` offset}@}:
>
> ```Scala
> enum Direction(val dx: Int, val dy: Int):
>   case Right extends Direction(1, 0)
>   case Up    extends Direction(0, 1)
>   case Left  extends Direction(-1, 0)
>   case Down  extends Direction(0, -1)
>
>   def leftTurn = Direction.values((ordinal + 1) % 4)
> ```
<!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

Here {@{`ordinal` \(`Direction.ordinal`\)}@} yields {@{the zero-based index of a variant}@}, and {@{`values` \(`Direction.values`\)}@} is {@{an immutable array containing all simple (non-parameterised) variants}@}. {@{Parameterised cases}@} do not {@{appear in this array}@}; only {@{simple ones receive ordinal numbers}@}. <!--SR:!2028-04-19,748,435!2028-10-23,907,449!2028-06-08,792,440!2028-10-10,891,449!2028-09-16,870,449!2028-08-21,844,449!2028-08-20,840,449-->

> [!example] __`Direction` definition expansion__
>
> The compiler generates {@{code roughly equivalent to}@}:
>
> ```Scala
> abstract class Direction(val dx: Int, val dy: Int):
>   def leftTurn = Direction.values((ordinal - 1) % 4)
>
> object Direction:
>   val Right = new Direction(1,0){ }
>   val Up    = new Direction(0,1){ }
>   val Left  = new Direction(-1,0){ }
>   val Down  = new Direction(0,-1){ }
> ```
<!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

Because enums are {@{essentially syntactic sugar}@} for {@{a sealed class and companion object}@}, they are {@{ideal for __domain modelling__}@} where {@{the data structure is large}@} but {@{operations on it are defined elsewhere}@}. <!--SR:!2028-11-11,923,449!2028-11-16,928,449!2028-09-12,866,449!2028-10-05,886,449!2028-10-07,888,449-->

> [!example] __`PaymentMethod` and `CardKind` definition__
>
> {@{A payment-method model}@} might look like:
>
> ```Scala
> enum PaymentMethod:
>   case CreditCard(kind: CardKind, holder: String, number: Long, expires: Date)
>   case PayPal(email: String)
>   case Cash
>
> enum CardKind:
>   case Visa, Mastercard, Amex
> ```
<!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

In summary, Scala's enums provide {@{a succinct and type-safe way to declare pure data structures}@}. They can be used as {@{compact replacements for case-class hierarchies}@}, or as {@{finite sets of values}@}, and may combine {@{parameterised and simple cases within the same declaration}@}. {@{Operations on these data types}@} are typically {@{expressed elsewhere—often via pattern matching or functional combinators}@}—keeping the data definitions {@{clean and focused solely on representation}@}. <!--SR:!2028-10-12,896,449!2028-11-19,931,449!2028-09-14,865,449!2028-05-29,784,440!2028-07-03,795,440!2028-09-06,857,449!2028-07-01,793,440-->

## objects

When {@{the semantics of a program}@} allow {@{only one logical value for a concept}@}, it is idiomatic to {@{represent it as a singleton object}@}. For example, {@{the empty set}@} in {@{an integer-set library}@}: <!--SR:!2028-10-18,899,449!2028-10-11,895,449!2028-11-22,934,449!2028-10-26,910,449!2028-05-10,767,440-->

> [!example] __`Empty` definition__
>
> For example, {@{the empty set}@} in {@{an integer-set library}@}:
>
> ```Scala
> object Empty extends IntSet {
>   def contains(x: Int): Boolean = false
>   def incl(x: Int): IntSet       = NonEmpty(x, Empty, Empty)
> }
> ```
<!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

Properties:

- __Singleton__ ::@:: – `Empty` exists only once; any reference to it evaluates to the same instance. <!--SR:!2028-10-07,891,449!2028-09-03,857,449-->
- __No construction needed__ ::@:: – Users do not create new `Empty()` objects; they simply refer to `Empty`. <!--SR:!2028-10-26,910,449!2028-10-29,910,449-->
- __Value semantics__ ::@:: – Because objects live in Scala's _term_ namespace, `Empty` is a value rather than a type. <!--SR:!2028-09-13,864,449!2028-08-30,853,449-->

### companion objects

Scala permits {@{a class and an object}@} to {@{share the same name}@} when {@{declared in the same source file}@}. These are called {@{__companions__}@}: <!--SR:!2028-11-23,935,449!2028-08-24,847,440!2028-08-19,839,449!2028-09-29,883,449-->

> [!example] __`IntSet` companion__
>
> These are called {@{__companions__}@}:
>
> ```Scala
> class IntSet { /* ... */ }
>
> object IntSet {
>   def singleton(x: Int): IntSet = NonEmpty(x, Empty, Empty)
> }
> ```
<!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

Properties of companion objects:

- separate namespaces ::@:: – Types reside in the _type_ namespace; values (including objects) reside in the _term_ namespace. <!--SR:!2028-07-30,822,440!2028-07-20,812,440-->
- mutual access ::@:: – A companion object can access private members of its class and vice versa. <!--SR:!2028-07-30,819,440!2028-09-28,882,449-->
- static-like behavior ::@:: – Since Scala lacks Java's `static` keyword, companion objects serve the same purpose for grouping utility functions or constants related to a class. <!--SR:!2028-07-12,804,440!2028-10-16,900,449-->
    - static-like behavior / factory methods ::@:: – Companion objects often provide convenient constructors, analogous to static factory methods in Java (`IntSet.singleton`). <!--SR:!2028-05-07,764,440!2028-11-13,925,449-->

Together, {@{singleton objects and companions}@} give Scala {@{concise, type-safe mechanisms}@} for {@{representing unique values and packaging helper functionality}@} without resorting to {@{mutable global state}@}. <!--SR:!2028-06-05,790,440!2028-11-10,922,449!2028-10-13,894,449!2028-06-04,789,440-->

## traits

Scala's {@{_trait_ mechanism}@} extends {@{the classical single-inheritance model of classes and objects}@} by allowing {@{a type to acquire functionality from an arbitrary number of traits}@}. {@{A trait}@} is declared with {@{the keyword `trait` instead of `abstract class`}@}, but it can contain {@{both abstract and concrete members}@}. <!--SR:!2028-11-19,931,449!2028-09-17,871,449!2028-09-20,874,449!2028-09-12,866,449!2028-09-24,878,449!2028-08-23,843,449-->

> [!example] __`trait Planar` example__
>
> {@{A trait}@} is declared with {@{the keyword `trait` instead of `abstract class`}@}, but it can contain {@{both abstract and concrete members}@}.
>
> ```Scala
> trait Planar {
>   def height: Int
>   def width: Int
>   def surface = height * width          // concrete method
> }
> ```
<!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

A trait may declare {@{_abstract fields or methods_}@}, which must be {@{supplied by a concrete subclass}@}. It may also declare {@{_concrete implementations_}@} that are {@{inherited automatically}@}. <!--SR:!2028-09-09,860,449!2028-09-05,859,449!2028-10-25,909,449!2028-06-11,795,440-->

Unlike {@{Java interfaces \(prior to Java 8\)}@}, traits can {@{maintain state and provide full method bodies}@}. <!--SR:!2028-10-11,892,449!2028-10-17,898,449-->

While {@{Scala classes}@} can {@{extend at most one superclass}@}, they may {@{mix in any number of traits}@}: <!--SR:!2028-09-17,871,449!2028-09-22,873,449!2028-10-17,901,449-->

> [!example] __extending multiple traits__
>
> While {@{Scala classes}@} can {@{extend at most one superclass}@}, they may {@{mix in any number of traits}@}:
>
> ```Scala
> class Square extends Shape with Planar with Movable { /* ... */ }
> ```
<!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

Here `Square` inherits from {@{the concrete class}@} `Shape` and incorporates {@{the contracts and implementations}@} of `Planar` and `Movable`. {@{The order of mixing}@} matters because {@{trait linearization}@} determines {@{which implementation is used when multiple traits provide the same member}@}. <!--SR:!2028-07-11,803,440!2028-10-21,902,449!2028-10-12,893,449!2028-11-16,928,449!2028-05-08,765,440-->

Traits therefore provide {@{a flexible way}@} to {@{compose behavior}@}, enabling {@{classes to conform to multiple supertypes}@} without violating {@{the single-inheritance rule for concrete classes}@}. <!--SR:!2028-11-13,925,449!2028-05-26,781,440!2028-09-09,863,449!2028-10-01,885,449-->

## expressions

Scala supports {@{expressions}@}, including {@{arithmetic expressions}@}. {@{Parentheses \(`()`\)}@} can be used to {@{prioritize evaluating some expressions over others first}@}. {@{Semicolons \(`;`\) to end an expression}@} are {@{optional in most cases}@}. You need it if you {@{put multiple expressions in one line}@}. <!--SR:!fsrs,2029-10-10T00:00:00.000Z,1145,1145.44606232,1,2,9,0,0,2026-08-22T00:00:00.000Z!fsrs,2029-12-07T00:00:00.000Z,1191,1191.26470738,1,2,9,0,0,2026-09-03T00:00:00.000Z!fsrs,2029-10-31T00:00:00.000Z,1161,1160.74715681,1,2,9,0,0,2026-08-27T00:00:00.000Z!fsrs,2029-07-29T00:00:00.000Z,1092,1091.66087084,1,2,9,0,0,2026-08-02T00:00:00.000Z!fsrs,2029-07-28T00:00:00.000Z,1092,1091.66087084,1,2,9,0,0,2026-08-01T00:00:00.000Z!fsrs,2029-11-29T00:00:00.000Z,1184,1183.64577796,1,2,9,0,0,2026-09-02T00:00:00.000Z!fsrs,2029-08-17T00:00:00.000Z,1107,1107.06552019,1,2,9,0,0,2026-08-06T00:00:00.000Z-->

Scala supports {@{conditional expressions}@}. Its syntax is {@{`if <predicate> then <expr if true> else <expr if false>`}@}. `<predicate>` is {@{always evaluated}@}. If {@{it is `true`}@}, then {@{`<expr if true>` is evaluated}@}. Else, {@{`<expr if false>` is evaluated}@}. <!--SR:!fsrs,2028-11-16T00:00:00.000Z,790,790.26040114,2.49272837,2,9,0,0,2026-09-18T00:00:00.000Z!fsrs,2028-11-23T00:00:00.000Z,795,795.23728243,2.49272837,2,9,0,0,2026-09-20T00:00:00.000Z!fsrs,2029-10-05T00:00:00.000Z,1142,1141.61620684,1,2,9,0,0,2026-08-20T00:00:00.000Z!fsrs,2029-06-12T00:00:00.000Z,1057,1056.88673602,1,2,9,0,0,2026-07-21T00:00:00.000Z!fsrs,2029-08-07T00:00:00.000Z,1099,1099.36699517,1,2,9,0,0,2026-08-04T00:00:00.000Z!fsrs,2029-12-14T00:00:00.000Z,1195,1195.07164214,1,2,9,0,0,2026-09-06T00:00:00.000Z-->

Scala supports {@{logical expressions}@}. They are {@{as in Java}@}, and includes {@{`true`, `false`, `!<expr>`, `<expr 1> && <expr 2>`, and `<expr 1> || <expr 2>`}@}. Evaluation uses {@{short circuiting}@}: If {@{`<expr 1>` evaluates to `true`}@}, then {@{`<expr 2>` is not evaluated in `<expr 1> || <expr 2>`}@}; if {@{`<expr 1>` evaluates to `false`}@}, then {@{`<expr 2>` is not evaluated in `<expr 1> && <expr 2>`}@}. <!--SR:!fsrs,2029-06-23T00:00:00.000Z,1065,1064.62815785,1,2,9,0,0,2026-07-24T00:00:00.000Z!fsrs,2029-11-18T00:00:00.000Z,1176,1176.0199518,1,2,9,0,0,2026-08-30T00:00:00.000Z!fsrs,2029-06-07T00:00:00.000Z,1053,1053.01305103,1,2,9,0,0,2026-07-20T00:00:00.000Z!fsrs,2030-03-19T00:00:00.000Z,1267,1267.08647061,1,2,9,0,0,2026-09-29T00:00:00.000Z!fsrs,2030-03-24T00:00:00.000Z,1271,1270.8605613,1,2,9,0,0,2026-09-30T00:00:00.000Z!fsrs,2029-11-03T00:00:00.000Z,1165,1164.5679841,1,2,9,0,0,2026-08-26T00:00:00.000Z!fsrs,2029-12-03T00:00:00.000Z,1187,1187.45608877,1,2,9,0,0,2026-09-03T00:00:00.000Z!fsrs,2029-11-08T00:00:00.000Z,1168,1168.38706892,1,2,9,0,0,2026-08-28T00:00:00.000Z-->

Scala supports {@{comparisons}@}. They are {@{as in Java}@}. <!--SR:!fsrs,2030-01-03T00:00:00.000Z,1210,1210.28222352,1,2,9,0,0,2026-09-11T00:00:00.000Z!fsrs,2029-09-06T00:00:00.000Z,1122,1122.43990816,1,2,9,0,0,2026-08-11T00:00:00.000Z-->

### anonymous functions

{@{Anonymous functions}@} allow us to {@{define functions without _naming_ them}@}. The full syntax is {@{`(<arg name 1>: <arg type 1>, ..., <arg name N>: <arg type N>) => <expr>`}@}. {@{The return type}@} {@{cannot be specified and is inferred from `<expr>`}@}. {@{The argument types}@} {@{can be omitted if it can be inferred}@}, e.g. {@{when defining an anonymous function to pass to an argument in a function call}@}. If {@{there is exactly 1 argument with an omitted argument type}@}, then {@{parentheses \(`()`\) are optional}@}. <!--SR:!2027-06-25,509,399!2027-05-05,464,390!2027-06-30,514,399!2027-07-21,531,399!fsrs,2031-08-29T00:00:00.000Z,1707,1707.12349263,1,2,9,0,0,2026-12-26T00:00:00.000Z!2027-06-08,492,399!2027-06-11,495,399!fsrs,2029-02-09T00:00:00.000Z,872,871.51586534,1,2,9,0,0,2026-09-21T00:00:00.000Z!2027-06-10,497,399!2027-05-23,479,390-->

For some reason, {@{call-by-name syntax}@} does not {@{work with anonymous functions}@}. <!--SR:!2027-06-28,511,399!2027-07-22,532,399-->

It can be treated as {@{_syntactic sugar_}@} for the following more verbose syntax: {@{`{ def f(<arg name 1>: <arg type 1>, ..., <arg name N>: <arg type N>) = <expr>; f }`}@} <!--SR:!2027-05-14,473,390!2027-06-13,497,399-->

### exceptions

Scala adopts {@{a familiar exception-handling model from Java}@}. {@{An exception}@} can be {@{raised at any point during evaluation}@} by using {@{the `throw` keyword}@}: <!--SR:!2028-10-08,892,449!2028-05-26,781,440!2028-09-29,883,449!2028-06-05,789,440-->

> [!example] __`throw` example__
>
> {@{An exception}@} can be {@{raised at any point during evaluation}@} by using {@{the `throw` keyword}@}:
>
> ```Scala
> throw exn
> ```
<!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

The expression immediately {@{terminates the current computation}@} and propagates {@{the supplied exception object (`exn`) up the call stack}@} until it is {@{caught by an appropriate handler}@} (e.g., {@{a surrounding `try-catch` block}@}). Because this construct {@{never yields a normal value}@}, {@{its type}@} is {@{the bottom type `Nothing`}@}, which fits {@{seamlessly into Scala's type system}@}. This guarantees that {@{any code following a `throw` statement}@} is {@{unreachable}@} and can be {@{omitted from static analysis}@}. <!--SR:!2028-04-16,745,435!2028-09-16,870,449!2028-10-22,906,449!2028-07-12,804,440!2028-09-19,870,449!2028-11-07,919,449!2028-07-16,805,440!2028-07-03,795,440!2028-09-25,876,449!2028-09-16,867,449!2028-06-29,788,435-->

{@{Exceptions in Scala}@} are represented as {@{subclasses of `java.lang.Throwable`}@}. {@{A typical definition}@} is: <!--SR:!2028-09-30,884,449!2028-08-09,829,440!2028-10-21,905,449-->

> [!example] __exception example__
>
> {@{Exceptions in Scala}@} are represented as {@{subclasses of `java.lang.Throwable`}@}. {@{A typical definition}@} is:
>
> ```Scala
> class BadInput(msg: String) extends Exception(msg)
> ```
<!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

#### exception handling

{@{Throwing an exception}@} terminates {@{the current computation unless caught with a `try`/`catch`}@}. For example: <!--SR:!2028-10-20,904,449!2028-06-02,787,440-->

> [!example] __exception handling example__
>
> {@{Throwing an exception}@} terminates {@{the current computation unless caught with a `try`/`catch`}@}. For example:
>
> ```Scala
> def validatedInput(): String =
>   try getInput()
>   catch {
>     case BadInput(msg) => println(msg); validatedInput()
>     case ex: Exception => println("fatal error; aborting"); throw ex
>   }
> ```
<!--SR:!fsrs,2027-01-25T00:00:00.000Z,32,32.01322223,1,2,2,0,0,2026-12-24T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

{@{The semantics of `try`/`catch`}@} is: {@{the body is evaluated}@}, and if {@{an exception is thrown}@}, control jumps {@{to the nearest matching handler}@}. It can be expressed via {@{a variant of the substitution model}@}: {@{`try e[throw ex] catch case x: Exc => handler`}@} is transformed into {@{`[x := ex]handler`}@}, where `e[X]` is {@{some arbitrary "_evaluation context_" that will evaluate `X` in the next step}@}. <!--SR:!2028-09-04,858,449!2028-11-20,932,449!2028-10-28,912,449!2028-10-24,908,449!2028-10-01,882,449!2027-10-28,569,420!2028-09-12,863,449!2028-10-12,893,449-->

While {@{exceptions}@} are {@{inexpensive in Scala}@}, they have {@{drawbacks}@}: \(annotation: 2 items: {@{no effect on function type, cross-evaluation context}@}\) <!--SR:!2028-04-18,747,435!2028-10-13,897,449!2028-09-08,862,449!2028-10-03,887,449-->

- no effect on function type ::@:: The types of functions that may throw are not reflected in the signature (unlike Java's `throws` clause). <!--SR:!2028-11-22,934,449!2028-10-05,889,449-->
- cross-evaluation context ::@:: Exceptions can only propagate within the current evaluation context \(e.g. current thread\). They do not propagate naturally across threads or asynchronous boundaries. <!--SR:!2028-08-19,842,449!2028-06-25,787,435-->

Because of {@{these issues}@}, it is sometimes preferable to treat {@{failures as ordinary values}@}. {@{This idea}@} is captured by {@{the `scala.util.Try` _monad_ type}@}. <!--SR:!2028-08-22,842,440!2028-07-13,805,440!2028-10-09,893,449!2028-11-12,924,449-->

### pattern matching

{@{__Pattern matching__}@} is {@{a functional programming technique}@} that allows {@{concise and type-safe deconstruction of algebraic data types}@}. It was introduced in languages such as {@{Haskell, ML, and later adopted by Scala}@}. It can replace {@{ad-hoc classification methods, unsafe casts, and tightly coupled object-oriented designs}@}. <!--SR:!2028-07-20,812,440!2028-06-26,788,435!2028-07-22,814,440!2028-05-06,762,435!2028-11-04,916,449-->

{@{The __match__ construct}@} generalises {@{a `switch` statement to arbitrary data structures}@}. {@{A match expressio}@} consists of {@{a _scrutinee_ followed by one or more case clauses}@}, each written as {@{`pattern => result`}@}. For instance, {@{evaluating an arithmetic expression}@} becomes: <!--SR:!2028-09-27,878,449!2028-08-27,847,449!2028-09-27,881,449!2028-08-25,848,449!2028-08-11,834,449!2028-10-02,883,449-->

> [!example] __evaluating `Expr`__
>
> For instance, {@{evaluating an arithmetic expression}@} becomes:
>
> ```Scala
> def eval(e: Expr): Int = e match {
>   case Number(n)       => n
>   case Sum(left, right) => eval(left) + eval(right)
> }
> ```
<!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

Patterns are built from {@{constructor names (`Number`, `Sum`), variable bindings (`n`, `left`, `right`)}@}, {@{wildcards (`_`), constants (`1`, `true`), and type tests (`x: Number`)}@}. {@{Variables in patterns}@} must {@{start with a lowercase letter}@}, while {@{constant identifiers}@} {@{begin with an uppercase letter (unless they are reserved words such as `null`, `true`, or `false`)}@}. A pattern may {@{only bind a particular variable name once}@}; therefore a pattern like {@{`Sum(x, x)` is illegal}@} because it would {@{attempt to bind the same variable twice}@}. <!--SR:!2028-09-10,864,449!2028-11-15,927,449!2028-09-14,868,449!2028-08-18,838,449!2028-11-05,917,449!2028-11-07,919,449!2028-11-16,928,449!2028-10-13,897,449!2028-06-09,793,440-->

When {@{a match expression is evaluated}@}, {@{the scrutinee value}@} is {@{compared against each pattern in order}@}. {@{The first matching pattern}@} determines {@{the result of the whole expression}@}. If {@{no pattern matches}@}, Scala {@{throws a `MatchError`}@}. {@{This behaviour}@} is illustrated by the following sequence: <!--SR:!2028-04-28,756,435!2028-10-31,915,449!2028-06-24,786,435!2028-10-10,894,449!2028-08-23,843,449!2028-10-20,901,449!2028-07-23,812,440!2028-04-29,757,435-->

> [!example] __pattern matching__
>
> When {@{a match expression is evaluated}@}, {@{the scrutinee value}@} is {@{compared against each pattern in order}@}. {@{The first matching pattern}@} determines {@{the result of the whole expression}@}. If {@{no pattern matches}@}, Scala {@{throws a `MatchError`}@}. {@{This behaviour}@} is illustrated by the following sequence:
>
> ```Scala
> eval(Sum(Number(1), Number(2)))
> ```
>
> which expands to:
>
> ```Scala
> Sum(Number(1), Number(2)) match {
>   case Number(n)       => n
>   case Sum(e1, e2)     => eval(e1) + eval(e2)
> }
> ```
>
> and ultimately {@{yields `3`}@}. <!--SR:!2028-11-03,915,449!2028-10-22,906,449!2028-06-12,796,440!2028-11-23,935,449!2028-09-28,882,449!2028-10-21,905,449!2028-10-22,906,449!2028-11-09,921,449!2028-07-08,800,440-->

{@{A common pitfall}@} is {@{the absence of compile-time guarantees}@} that {@{all cases have been handled}@}. Consider: <!--SR:!2028-10-12,896,449!2028-11-21,933,449!2028-10-14,898,449-->

> [!example] __non-exhaustive pattern matching__
>
> {@{A common pitfall}@} is {@{the absence of compile-time guarantees}@} that {@{all cases have been handled}@}. Consider:
>
> ```Scala
> def eval(e: Expr): Int = e match {
>   case Sum(left, right) => eval(left) + eval(right)
> }
> ```
>
> This {@{compiles fine}@} but will {@{throw a runtime `MatchError` when invoked with a `Number`}@}. <!--SR:!2028-05-16,773,440!2028-04-16,745,435!2028-11-10,922,449!2028-09-09,863,449!2028-07-12,801,440-->

To {@{enforce exhaustive matching}@}, Scala allows {@{the __sealed__ modifier on an abstract class or trait}@}. {@{A sealed type}@} restricts {@{its subclasses to be defined in the same file}@}, enabling the compiler to {@{verify that every possible subclass is covered by pattern clauses}@}: <!--SR:!2028-08-29,852,449!2028-10-29,913,449!2028-06-28,790,435!2028-10-22,906,449!2028-11-07,922,449-->

> [!example] __sealed types__
>
> To {@{enforce exhaustive matching}@}, Scala allows {@{the __sealed__ modifier on an abstract class or trait}@}. {@{A sealed type}@} restricts {@{its subclasses to be defined in the same file}@}, enabling the compiler to {@{verify that every possible subclass is covered by pattern clauses}@}:
>
> ```Scala
> sealed abstract class Expr
> case class Number(n: Int) extends Expr
> case class Sum(left: Expr, right: Expr) extends Expr
> ```
>
> With {@{this sealed hierarchy}@}, {@{the previous incomplete `eval` definition}@} will {@{_still_ compile but with a _warning_}@}; the compiler reports {@{a missing case for `Number`}@}. <!--SR:!2028-11-08,920,449!2028-10-26,910,449!2028-11-06,918,449!2028-08-07,827,449!2028-05-10,767,440!2028-09-26,880,449!2028-08-08,828,449!2028-10-02,886,449!2028-05-13,769,435-->

{@{Pattern matching}@} can also be {@{embedded directly in type definitions}@}. For example, {@{adding an `eval` method to the base trait}@} leverages {@{pattern matching internally}@}: <!--SR:!2028-09-15,869,449!2028-10-03,887,449!2028-06-12,796,440!2028-09-10,864,449-->

> [!example] __`Expr.eval` definition__
>
> {@{Pattern matching}@} can also be {@{embedded directly in type definitions}@}. For example, {@{adding an `eval` method to the base trait}@} leverages {@{pattern matching internally}@}:
>
> ```Scala
> sealed abstract class Expr {
>   def eval: Int = this match {
>     case Number(n)       => n
>     case Sum(left, right) => left.eval + right.eval
>   }
> }
> ```
>
> Here each subclass inherits {@{a uniform `eval` implementation}@} that relies on {@{the structural patterns of the hierarchy}@}. <!--SR:!2028-07-01,790,440!2028-08-18,841,449!2028-05-01,759,435!2028-10-19,903,449!2028-10-05,889,449!2028-08-25,845,449-->

Here each subclass inherits {@{a uniform `eval` implementation}@} that relies on {@{the structural patterns of the hierarchy}@}. This approach decouples {@{data representation from behaviour}@} while still permitting {@{concise and type-safe operations across all constructors}@}. <!--SR:!2028-10-27,911,449!2028-07-13,805,440!2028-10-29,913,449!2028-08-26,846,449-->

### for expressions

{@{A Scala _for-expression_}@} is {@{a syntactic construct}@} that combines {@{one or more _generators_ and optional _filters_}@} to produce {@{a new collection from existing ones}@}. {@{Its canonical form}@} is <!--SR:!2028-11-18,930,449!2028-07-27,819,440!2028-11-01,916,449!2028-09-14,868,449!2028-09-26,877,449-->

> [!example] __`for` expression__
>
> {@{A Scala _for-expression_}@} is {@{a syntactic construct}@} that combines {@{one or more _generators_ and optional _filters_}@} to produce {@{a new collection from existing ones}@}. {@{Its canonical form}@} is
>
> ```Scala
> for s yield e
> ```
>
> where `s` denotes {@{a sequence of generators and filters}@}, and `e` is {@{an expression whose value becomes an element of the resulting collection}@}. <!--SR:!2028-07-09,801,440!2028-09-27,881,449!2028-08-11,831,435!2028-06-03,788,440!2028-10-06,890,449!2028-07-11,803,440!2028-07-14,803,440-->

{@{A __generator__}@} has {@{the shape `p <- expr`}@}. Here {@{`expr`}@} must {@{evaluate to something _traversable_}@} \(such as {@{a `Seq`, `Set`, or any type that implements `map`, `flatMap`, and `withFilter`}@}\), while {@{`p`}@} is {@{a pattern that will be bound to each element produced by `expr` during iteration}@}. For example, in <!--SR:!2028-09-06,857,449!2028-11-18,930,449!2028-05-21,777,440!2028-07-25,814,440!2028-09-15,866,449!2028-08-24,847,440!2028-10-03,887,449-->

> [!example] __`for` generator__
>
> {@{A __generator__}@} has {@{the shape `p <- expr`}@}. Here {@{`expr`}@} must {@{evaluate to something _traversable_}@} \(such as {@{a `Seq`, `Set`, or any type that implements `map`, `flatMap`, and `withFilter`}@}\), while {@{`p`}@} is {@{a pattern that will be bound to each element produced by `expr` during iteration}@}. For example, in
>
> ```Scala
> for i <- 1 until n yield i * 2
> ```
>
> {@{the generator `i <- 1 until n`}@} iterates over {@{the range `1 until n`}@}, binding {@{each integer to `i`}@}. <!--SR:!2028-09-06,857,449!2028-09-10,864,449!2028-08-21,844,449!2028-10-05,889,449!2028-11-13,925,449!2028-10-28,912,449!2028-05-09,766,440!2028-10-06,887,449!2028-08-15,835,449!2028-08-16,839,449-->

For-expressions also support {@{pattern matching in _generator_ positions}@}. This feature allows {@{_filtering_ and deconstructing complex data structures directly}@} within the loop: <!--SR:!2028-11-12,924,449!2028-09-25,879,449-->

> [!example] __`for` generator with pattern matching__
>
> For-expressions also support {@{pattern matching in _generator_ positions}@}. This feature allows {@{_filtering_ and deconstructing complex data structures directly}@} within the loop:
>
> ```Scala
> def bindings(x: JSON): List[(String, JSON)] = x match
>   case JSON.Obj(bindings) => bindings.toList
>   case _                  => Nil
> for
>   case ("phoneNumbers", JSON.Seq(numberInfos)) <- bindings(jsData)
>   numberInfo <- numberInfos
>   case ("number", JSON.Str(number)) <- bindings(numberInfo)
>   if number.startsWith("852")
> yield number
> ```
>
> {@{The resulting sequence}@} contains {@{phone numbers beginning with the country code `"852"`}@}. <!--SR:!2028-05-09,766,440!2028-07-18,810,440!2028-09-30,884,449!2028-11-23,935,449-->

Here, {@{the `case` prefixes}@} act as {@{guards}@} that keep {@{only those elements matching the specified pattern}@}. <!--SR:!2028-10-10,894,449!2028-02-18,689,420!2029-01-04,972,460-->

{@{A __filter__}@} is written as {@{`if cond`}@}, where {@{`cond`}@} is {@{a boolean expression evaluated for each element of the preceding generators}@}. Filters prune {@{the intermediate results before they reach the final expression}@}. <!--SR:!2028-11-10,922,449!2028-09-18,872,449!2028-05-07,764,435!2028-06-04,789,440!2028-11-06,918,449-->

{@{Two important rules}@} govern {@{for-expressions}@}. First, {@{the sequence of generators and filters}@} must {@{begin with a generator}@}; {@{a filter}@} cannot {@{appear before all generators}@}. Second, when {@{multiple generators are present}@}, {@{the _last_ one}@} {@{varies fastest}@}, analogous to {@{nested loops in imperative languages}@}. Consequently, {@{the first generator}@} is {@{evaluated once per outer iteration}@}, while {@{subsequent generators iterate fully}@} for each {@{value of their predecessors}@}. <!--SR:!2028-08-21,841,449!2028-09-25,876,449!2028-11-02,914,449!2028-09-07,861,449!2028-09-25,879,449!2028-10-20,904,449!2028-05-28,783,440!2028-10-14,895,449!2028-05-16,772,440!2028-09-24,878,449!2028-05-20,776,440!2028-10-13,897,449!2028-09-10,864,449!2028-08-20,843,449-->

Note that `for` expressions {@{desugar to `map`, `flatMap`, and `withFilter`}@}. Since these operations {@{usually return the same type as that of the original collection}@}, this means {@{the resulting type of is usually the same type as the starting collection type}@}. <!--SR:!2028-11-19,931,449!2028-11-02,917,449!2028-11-01,916,449-->

{@{These rules}@} enable {@{concise expression of complex iterations}@}, automatically translating into {@{calls to `map`, `flatMap`, and `withFilter` behind the scenes}@}. In summary, {@{`for` expressions}@} {@{enhance readability}@} by hiding {@{the boilerplate of nested function calls while preserving the underlying functional structure}@}. <!--SR:!2028-10-14,898,449!2028-10-16,897,449!2028-06-07,791,440!2028-09-21,872,449!2028-05-27,782,440!2028-09-18,869,449-->

#### for expression examples

In {@{many algorithmic problems}@} one must enumerate {@{combinations of elements that satisfy a set of constraints}@}. An example is the search for {@{all pairs of positive integers $(i,j)$}@} such that {@{$1\le j<i<n$ and the sum $i+j$ is prime}@}. {@{The natural way to solve this}@} in Scala is to generate {@{the Cartesian product of two ranges, filter the result, and collect the admissible pairs}@}. {@{The generation step}@} can be expressed as {@{a nested sequence construction}@}: <!--SR:!2028-09-24,878,449!2028-10-14,898,449!2028-09-27,881,449!2028-07-18,810,440!2028-10-12,896,449!2028-11-17,929,449!2028-06-03,787,440!2028-07-11,803,440-->

> [!example] __all pairs of positive integers that sum to prime__
>
> {@{The generation step}@} can be expressed as {@{a nested sequence construction}@}:
>
> ```Scala
> (1 until n).map(i => (1 until i).map(j => (i, j))).foldRight(Seq.empty[(Int, Int)])(_ ++ _)
> // The last operation is common, and is called `flatten`
> (1 until n).map(i => (1 until i).map(j => (i, j))).flatten
> // Equivalent code using the law: `xs.flatMap(f) = xs.map(f).flatten`
> (1 until n).flatMap(i => (1 until i).map(j => (i, j)))
> ```
<!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

Here {@{`until`}@} creates {@{an exclusive range}@}; for each {@{outer element `i`}@}, we build {@{an inner range from 1 to $i-1$}@} and map it to {@{the pair `(i,j)`}@}. {@{The `flatMap`}@} then concatenates {@{all these inner sequences into a single flat sequence of pairs}@}. The latter operation is equivalent to {@{first mapping \(`map`\) and then flattening \(`flatten`\)}@}. Both approaches yield {@{a sequence of all admissible $(i,j)$ pairs}@}. {@{A more idiomatic Scala solution}@} uses a {@{_for-comprehension_}@}: <!--SR:!2028-07-05,794,440!2028-10-27,911,449!2028-09-23,877,449!2028-10-09,893,449!2028-08-04,824,440!2028-10-22,906,449!2028-05-22,778,440!2028-05-15,772,440!2028-10-20,901,449!2028-05-31,785,440!2028-08-02,822,440-->

> [!example] __all pairs of positive integers that sum to prime__
>
> {@{A more idiomatic Scala solution}@} uses a {@{_for-comprehension_}@}:
>
> ```Scala
> for {
>   i <- 1 until n
>   j <- 1 until i
>   if isPrime(i + j)
> } yield (i, j)
> ```
<!--SR:!fsrs,2027-01-25T00:00:00.000Z,32,32.01322223,1,2,2,0,0,2026-12-24T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

{@{The comprehension}@} automatically expands into {@{the `flatMap`/`map`/`filter` chain}@} shown above. Once {@{the sequence of pairs is available}@}, {@{a simple filter}@} extracts {@{those whose sum is prime}@}: <!--SR:!2028-05-23,779,440!2028-10-07,888,449!2028-09-17,871,449!2028-11-05,920,449!2028-07-26,815,440-->

> [!example] __all pairs of positive integers that sum to prime__
>
> Once {@{the sequence of pairs is available}@}, {@{a simple filter}@} extracts {@{those whose sum is prime}@}:
>
> ```Scala
> xs.filter { case (x, y) => isPrime(x + y) }
> ```
>
> {@{Combining these steps}@} gives {@{a concise expression}@} that performs {@{the combinatorial search in one line}@}. <!--SR:!2028-09-22,876,449!2028-08-17,837,449!2028-05-15,772,440!2028-04-25,753,435!2028-11-08,923,449!2028-07-19,808,440-->

{@{The classic eight-queens problem}@} asks for {@{all ways to place eight queens on an $8\times 8$ chessboard}@} so that {@{no two threaten each other}@}. {@{The constraints}@} are that queens cannot {@{share a row, column, or diagonal}@}. {@{A general solution for an arbitrary board size $n$}@} can be {@{expressed recursively}@}: for {@{each partially constructed placement of $k-1$ queens}@}, extend it by {@{placing the $k^{th}$ queen in every safe column}@}. {@{A concise Scala implementation}@} uses {@{a nested `for`-comprehension}@} that {@{naturally encodes the recursion}@}: <!--SR:!2028-07-15,804,440!2028-07-13,805,440!2028-10-19,900,449!2028-05-27,782,440!2028-10-16,897,449!2028-05-07,763,435!2028-09-18,872,449!2028-07-06,795,440!2028-10-18,902,449!2028-10-03,887,449!2028-08-11,831,449!2028-07-06,798,440-->

> [!example] __<!-- markdown separator -->_n_-queens problem__
>
> {@{A concise Scala implementation}@} uses {@{a nested `for`-comprehension}@} that {@{naturally encodes the recursion}@}:
>
> ```Scala
> def queens(n: Int): Set[List[Int]] = {
>   def placeQueens(k: Int): Set[List[Int]] =
>     if (k == 0) Set(Nil)
>     else for {
>       prevSol <- placeQueens(k - 1)  // existing solutions with k-1 queens
>       col     <- 0 until n           // try every column in the new row
>       if isSafe(col, prevSol)        // check safety against earlier queens
>     } yield col :: prevSol
>   placeQueens(n)
> }
> ```
<!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

{@{The list `prevSol`}@} records {@{the columns of previously placed queens}@}, with {@{the most recent queen}@} at {@{the head of the list}@}. {@{The helper `isSafe`}@} determines whether {@{a queen can be added in column `col`}@} on {@{the next row (row index equal to `prevSol.length`)}@}. {@{A straightforward recursive definition}@} is: <!--SR:!2028-10-04,885,449!2028-09-22,876,449!2028-09-16,870,449!2028-10-20,904,449!2028-08-08,831,449!2028-05-31,785,440!2028-08-30,850,449!2028-10-21,902,449-->

> [!example] __<!-- markdown separator -->_n_-queens problem__
>
> {@{The helper `isSafe`}@} determines whether {@{a queen can be added in column `col`}@} on {@{the next row (row index equal to `prevSol.length`)}@}. {@{A straightforward recursive definition}@} is:
>
> ```Scala
> def isSafe(col: Int, queens: List[Int]): Boolean =
>   !checks(col, 1, queens)
>
> private def checks(col: Int, delta: Int, queens: List[Int]): Boolean = queens match {
>   case qcol :: others =>
>     qcol == col
>     || (qcol - col).abs == delta       // vertical or diagonal attack
>     || checks(col, delta + 1, others)
>   case Nil => false
> }
> ```
>
> Here {@{`delta`}@} represents {@{the row distance between the new queen and each already-placed queen}@}. If any queen {@{shares a column}@} ({@{`qcol == col`}@}) or {@{lies on a diagonal}@} ({@{absolute difference of columns equals `delta`}@}), {@{the placement is unsafe}@}. <!--SR:!2028-08-30,853,449!2028-06-11,795,440!2028-10-25,909,449!2028-04-30,758,435!2028-08-30,850,449!2028-09-16,870,449!2028-05-11,768,440!2028-10-11,892,449!2028-06-04,788,440!2028-08-29,851,449!2028-09-18,869,449-->

#### for expressions in other languages

{@{Many other languages}@} offer {@{similar declarative mechanisms for combinatorial enumeration}@}. For instance, {@{Python's list comprehensions, Haskell's list comprehensions, and F\#'s sequence expressions}@} all allow {@{concise generation of nested pairs subject to predicates}@}: <!--SR:!2028-10-02,886,449!2028-08-27,850,449!2028-09-11,865,449!2028-10-08,892,449-->

> [!example] __for expressions in other languages__
>
> For instance, {@{Python's list comprehensions}@}:
>
> ```Python
> [(i, j) for i in range(1, n) for j in range(1, i) if is_prime(i + j)]
> ```
>
> {@{Haskell's list comprehensions}@}, and:
>
> ```Haskell
> [(i, j) | i <- [1..n], j <- [1..i], isPrime (i+j)]
> ```
>
> {@{F\#'s sequence expressions}@}:
>
> ```F#
> [for i in 1 .. n-1 do for j in 1 .. i-1 do if isPrime(i + j) then yield (i, j)]
> ```
>
> all allow {@{concise generation of nested pairs subject to predicates}@}. <!--SR:!2027-09-29,545,415!2028-07-07,799,435!2028-04-22,750,435!2028-09-06,860,449-->

These examples mirror {@{the Scala `for`-comprehension shown above}@}, illustrating {@{a common functional paradigm}@}: iterate {@{over nested ranges}@}, filter {@{by a condition}@}, and collect {@{the results into a new collection}@}. <!--SR:!2028-06-07,791,440!2028-10-06,887,449!2028-04-10,739,435!2028-07-18,807,440!2028-09-05,859,449-->

#### desugaring for expressions

{@{The Scala _for_ notation}@} is a concise syntax for expressing {@{compositional queries over collections}@}. {@{Its semantics}@} are essentially equivalent to {@{the map–flatMap–filter pipeline}@} that underlies {@{many database query languages}@}, and it can be applied to {@{any type that supplies `map`, `flatMap` and `withFilter` \(lazy version of `filter`\)}@}. <!--SR:!2028-09-23,877,449!2028-11-08,920,449!2028-05-12,769,440!2028-09-03,857,449!2028-09-21,875,449!2028-11-20,932,449-->

The compiler rewrites {@{a `for` expression}@} as {@{a composition of `map`, `flatMap` and a lazy variant of `filter` called `withFilter`}@}.  For instance, {@{the simple generator}@}: <!--SR:!2028-07-02,794,440!2028-11-05,920,449!2028-08-17,840,449-->

> [!example] __rewriting `for` generator__
>
> For instance, {@{the simple generator}@}:
>
> ```Scala
> for x <- e1 yield e2
> ```
>
> becomes, using {@{`map`}@},
>
> ```Scala
> e1.map(x => e2)
> ```
<!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

{@{A more elaborate form of _for_}@} that mixes {@{generators and guards}@}: <!--SR:!2028-11-09,921,449!2028-07-04,795,440-->

> [!example] __rewriting `for` guard__
>
> {@{A more elaborate form of _for_}@} that mixes {@{generators and guards}@}:
>
> ```Scala
> for x <- e1 if pred; s yield e2
> ```
>
> is rewritten using {@{`withFilter` \(lazy version of `filter`\)}@} as
>
> ```Scala
> for x <- e1.withFilter(x => pred); s yield e2
> ```
<!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

{@{Another form of _for_}@} that has {@{a nested generator}@}: <!--SR:!2028-10-20,904,449!fsrs,2029-10-09T00:00:00.000Z,1140,1140.01978295,1,2,9,0,0,2026-08-26T00:00:00.000Z-->

> [!example] __rewriting `for` nested generators__
>
> {@{Another form of _for_}@} that has {@{a nested generator}@}:
>
> ```Scala
> for x <- e1; y <- e2; s yield e3
> ```
>
> using {@{`flatMap`}@}, turns into
>
> ```Scala
> e1.flatMap(x => for y <- e2; s yield e3)
> ```
<!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

An example is {@{the prime-pair generator}@}: <!--SR:!2028-09-12,866,449-->

> [!example] __prime pair generator__
>
> An example is {@{the prime-pair generator}@}:
>
> ```Scala
> for {
>   i <- 1 until n
>   j <- 1 until i
>   if isPrime(i + j)
> } yield (i, j)
> ```
>
> which expands to
>
> ```Scala
> (1 until n).flatMap(i =>
>   (1 until i).withFilter(j => isPrime(i + j)).map(j => (i, j)))
> ```
<!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

Because `for` desugars to {@{calls on `map`, `flatMap` and `withFilter`}@}, {@{any type that implements these methods}@} can be {@{queried with the same syntax}@}.  {@{This abstraction}@} is exploited by {@{database access libraries}@} such as {@{_Slick_ or _Quill_, and big-data engines like _Spark_}@}, where {@{a collection of rows in a remote table}@} can be treated like {@{an ordinary Scala collection}@}. <!--SR:!2028-05-22,778,440!2028-04-30,758,435!2028-09-18,872,449!2028-10-18,902,449!2028-06-10,794,440!2028-09-30,884,449!2028-09-11,865,449!2028-11-07,919,449-->

Thus, {@{the _for_ notation}@} serves as a bridge between {@{functional programming idioms and declarative query languages}@}, providing {@{a uniform, type-safe, and compositional way}@} to express {@{data transformations across a wide range of contexts}@}. <!--SR:!2028-10-02,883,449!2028-07-19,811,440!2028-08-06,826,449!2028-07-10,802,440-->

## definitions

To {@{give a name `<name>`}@} to {@{an expression `<expr>`}@}, use {@{`def <name>: <type> = <expr>`}@}. {@{`<type>`}@} is {@{optional if the type of `<expr>` can be _inferred_}@}. In particular, if {@{`<expr>` uses `<name>` \(recursion\)}@}, then {@{the type of `<expr>` needs to be specified}@}. Note that {@{`<expr>`}@} is not evaluated when {@{`<name>` is defined}@}. To {@{evaluate `<expr>` when `<name>` is defined}@}, use {@{`val` instead of `def`}@}. <!--SR:!fsrs,2029-08-23T00:00:00.000Z,1111,1110.91195779,1,2,9,0,0,2026-08-08T00:00:00.000Z!fsrs,2029-08-12T00:00:00.000Z,1103,1103.2172026,1,2,9,0,0,2026-08-05T00:00:00.000Z!fsrs,2029-12-28T00:00:00.000Z,1206,1206.48213635,1,2,9,0,0,2026-09-09T00:00:00.000Z!fsrs,2028-11-13T00:00:00.000Z,788,787.77065617,2.49272837,2,9,0,0,2026-09-17T00:00:00.000Z!fsrs,2030-03-09T00:00:00.000Z,1260,1259.53358194,1,2,9,0,0,2026-09-26T00:00:00.000Z!fsrs,2029-10-29T00:00:00.000Z,1161,1160.74715681,1,2,9,0,0,2026-08-25T00:00:00.000Z!fsrs,2029-12-09T00:00:00.000Z,1191,1191.26470738,1,2,9,0,0,2026-09-05T00:00:00.000Z!fsrs,2029-08-22T00:00:00.000Z,1111,1110.91195779,1,2,9,0,0,2026-08-07T00:00:00.000Z!fsrs,2028-11-20T00:00:00.000Z,793,792.74924004,2.49272837,2,9,0,0,2026-09-19T00:00:00.000Z!fsrs,2029-07-23T00:00:00.000Z,1088,1087.80493378,1,2,9,0,0,2026-07-31T00:00:00.000Z!fsrs,2029-12-27T00:00:00.000Z,1206,1206.48213635,1,2,9,0,0,2026-09-08T00:00:00.000Z-->

Expressions can be {@{parameterized}@}. Use {@{`def <name>(<parm name 1>: <parm type 1>, ... <parm name N>: <parm type N>): <return type> = <expr>`}@}. {@{`<return type>`}@} is {@{optional if the type of `<expr>` can be _inferred_}@}. Expressions are evaluated by {@{replacing each occurrence of `<para name K>` by the actual parameters}@} when {@{the function is evaluated \(see [§ evaluation](#evaluation)\)}@}. <!--SR:!fsrs,2029-08-17T00:00:00.000Z,1107,1107.06552019,1,2,9,0,0,2026-08-06T00:00:00.000Z!2028-07-18,780,330!fsrs,2028-04-13T00:00:00.000Z,579,578.58140471,5.00637887,2,9,0,0,2026-09-12T00:00:00.000Z!fsrs,2029-11-04T00:00:00.000Z,1165,1164.5679841,1,2,9,0,0,2026-08-27T00:00:00.000Z!fsrs,2030-02-27T00:00:00.000Z,1252,1251.97430334,1,2,9,0,0,2026-09-24T00:00:00.000Z!fsrs,2029-12-02T00:00:00.000Z,1187,1187.45608877,1,2,9,0,0,2026-09-02T00:00:00.000Z-->

### multiple parameter lists

Scala 3 supports {@{multiple parameter lists}@}, e.g. {@{`def <name>(<param list 1>)...(<param list N>): <return type> = <expr>`}@}. <!--SR:!2027-06-18,502,399!2027-07-02,515,399-->

When {@{you call the function \(function application\)}@}, you need to {@{provide _all_ arguments in _all_ parameter lists}@} with {@{the _same_ grouping as the function parameter lists}@} too. To support this, {@{function application}@} is {@{left-associative}@}, i.e. {@{`f(a)(b)` is `(f(a))(b)`}@}. <!--SR:!2027-06-11,498,399!2027-04-29,458,390!2027-07-16,527,399!2027-06-27,510,399!2027-05-09,468,390!2027-07-24,534,399-->

Strictly speaking, {@{multiple parameter lists}@} is {@{distinct from _currying_}@}. However, if {@{you use one parameter list for each argument}@}, then you are {@{currying a function}@} by converting {@{the function into a sequence of functions that each takes a single argument}@}. <!--SR:!2027-07-23,533,399!2027-05-06,465,390!fsrs,2029-02-09T00:00:00.000Z,872,871.51586534,1,2,9,0,0,2026-09-21T00:00:00.000Z!2027-04-26,455,390!2027-05-25,481,390-->

### extension methods

{@{Extension methods}@} define {@{extra members to a class while being outside the class definition}@}. They are useful for {@{adding utility methods to a class}@}. To define an extension, start with the syntax {@{`extension (<arg name>: <arg type>)` \(no trailing colon\)}@}, and then {@{start a newline and indent}@} to {@{add the extra methods}@}. <!--SR:!2027-06-09,493,399!fsrs,2030-09-16T00:00:00.000Z,1443,1443.42418977,1,2,9,0,0,2026-10-04T00:00:00.000Z!2027-05-13,472,390!fsrs,2029-02-25T06:01:36.692Z,986,985.8846373,1,2,9,0,0,2026-06-15T06:01:36.692Z!2027-07-18,528,399!2027-05-07,466,390-->

When {@{defining extension methods}@}, they cannot {@{access `private` members of the class}@}. They also cannot {@{access `this`}@} but must use {@{the name defined in the starting `extension` line}@}. <!--SR:!2027-05-07,466,390!2027-06-29,513,399!2027-07-23,533,399!2027-07-19,530,399-->

To {@{call extension methods}@}, they need to be {@{visible in the calling context}@}. {@{The exact rules}@} are {@{hard to explain now}@}, and some common cases are {@{companion object of the type \(code `object <name>` where `<name>` is the same as that of the type\)}@} and {@{defined or imported in the current scope}@}. <!--SR:!2027-05-11,470,390!2027-06-19,503,399!2027-06-17,501,399!2027-07-08,521,399!2027-07-25,535,399!2027-06-26,510,399-->

### varargs

Scala permits {@{a single method or constructor parameter}@} to be {@{declared as _repeated_}@}, meaning the caller may {@{supply any number of arguments of that type}@}. {@{A repeated parameter}@} is written with {@{an asterisk (`*`) after the element type}@}, e.g.: <!--SR:!2028-05-28,783,440!2028-11-01,913,449!2028-10-04,888,449!2028-10-21,902,449!2028-11-22,934,449-->

> [!example] __varargs__
>
> {@{A repeated parameter}@} is written with {@{an asterisk (`*`) after the element type}@}, e.g.:
>
> ```Scala
> def sum(nums: Int*): Int = nums.sum
> ```
<!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

The compiler {@{desugars `nums` to a `Seq[Int]`}@}, so inside the method it behaves {@{like any other sequence}@}. {@{The call syntax}@} remains {@{that of ordinary arguments}@}: <!--SR:!2028-06-08,792,440!2028-11-03,918,449!2028-10-14,898,449!2028-06-05,790,440-->

> [!example] __calling varargs function__
>
> {@{The call syntax}@} remains {@{that of ordinary arguments}@}:
>
> ```Scala
> sum(1, 2, 3)  // returns 6
> sum()         // returns 0
> ```
<!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

Repeated parameters are especially handy for {@{constructing collections without an explicit intermediate `List` or `Vector`}@}. For instance, {@{the `Polynomial` class}@} can accept {@{an arbitrary number of `(Int, Double)` bindings}@}: <!--SR:!2028-05-20,775,440!2028-04-26,754,435!2028-07-17,809,440-->

> [!example] __`Polynomial` with varargs constructor__
>
> For instance, {@{the `Polynomial` class}@} can accept {@{an arbitrary number of `(Int, Double)` bindings}@}:
>
> ```Scala
>
> class Polynomial(nonZeroTerms: Map[Int, Double]) {
>   def this(bindings: (Int, Double)*) = this(bindings.toMap)
>   /* ... */
> }
> ```
>
> Now one can {@{write succinctly}@}:
>
> ```Scala
> val p = Polynomial(1 -> 2.0, 3 -> 4.5, 5 -> -1.0)
> ```
>
> because the compiler bundles {@{the supplied pairs into a `Seq[(Int, Double)]`}@}. <!--SR:!2028-11-14,926,449!2028-09-08,862,449!2028-09-14,865,449!2028-10-28,912,449-->

{@{Varargs}@} provide {@{a concise and type-safe alternative to variadic C functions}@} while preserving {@{Scala's functional collection APIs}@}. <!--SR:!2028-11-20,932,449!2028-07-16,808,440!2028-09-13,864,449-->

## evaluation

The {@{2 major evaluation strategies for functions}@} are {@{call by value \(CBV\) and call by name \(CBN\)}@}. Scala by default uses {@{CBV}@}. To {@{specify CBN for a particular parameter}@}, {@{specify the type using `=> <type>` instead of `<type>`}@}. <!--SR:!fsrs,2029-10-19T00:00:00.000Z,1153,1153.10014712,1,2,9,0,0,2026-08-23T00:00:00.000Z!fsrs,2029-09-11T00:00:00.000Z,1126,1126.27892251,1,2,9,0,0,2026-08-12T00:00:00.000Z!fsrs,2028-11-08T00:00:00.000Z,785,785.28000147,2.49272837,2,9,0,0,2026-09-15T00:00:00.000Z!fsrs,2028-11-09T00:00:00.000Z,785,785.28000147,2.49272837,2,9,0,0,2026-09-16T00:00:00.000Z!fsrs,2029-09-30T00:00:00.000Z,1138,1137.78464757,1,2,9,0,0,2026-08-19T00:00:00.000Z-->

### tail recursion

Scala 3 optimizes {@{_direct_ tail calls to the _current_ function}@} by {@{reusing the current stack frame}@}. To ensure {@{this optimization occurs}@}, {@{annotate the function with `@scala.annotation.tailrec`}@}. This will {@{cause a compilation error if the optimization cannot be applied}@}. <!--SR:!2027-06-07,491,399!2027-05-10,469,390!2027-07-10,522,399!2027-07-21,531,399!2027-06-25,509,399-->

## scoping

Scala {@{creates a new scope}@} using {@{braces \(`{}`\)}@}. Since {@{Scala 3}@}, {@{indentation after `=`, `then`, `else`, etc. can be used as well \(like Python\)}@}. The {@{last element \(statement\) of a scope}@} is {@{the expression that determines the value of that scope}@}. The motivation of scoping is to {@{avoid _namespace pollution_}@}. <!--SR:!fsrs,2029-06-18T00:00:00.000Z,1061,1060.7584061,1,2,9,0,0,2026-07-23T00:00:00.000Z!fsrs,2029-07-28T00:00:00.000Z,1092,1091.66087084,1,2,9,0,0,2026-08-01T00:00:00.000Z!fsrs,2029-09-02T00:00:00.000Z,1119,1118.59914239,1,2,9,0,0,2026-08-10T00:00:00.000Z!fsrs,2029-10-09T00:00:00.000Z,1145,1145.44606232,1,2,9,0,0,2026-08-21T00:00:00.000Z!fsrs,2029-10-14T00:00:00.000Z,1149,1149.27403969,1,2,9,0,0,2026-08-22T00:00:00.000Z!fsrs,2029-06-27T00:00:00.000Z,1068,1068.495917,1,2,9,0,0,2026-07-25T00:00:00.000Z!fsrs,2029-12-08T00:00:00.000Z,1191,1191.26470738,1,2,9,0,0,2026-09-04T00:00:00.000Z-->

Scala uses {@{lexical scoping}@} with {@{\(variable\) shadowing}@}. That is, {@{each occurrence of a name}@} refers to {@{the definition of the name appearing in the _innermost_ scope \(shadowing\)}@} according to {@{the _source code_ \(lexical scoping\)}@}. <!--SR:!fsrs,2028-04-18T00:00:00.000Z,582,582.3769952,5.00637887,2,9,0,0,2026-09-14T00:00:00.000Z!fsrs,2029-11-19T00:00:00.000Z,1176,1176.0199518,1,2,9,0,0,2026-08-31T00:00:00.000Z!fsrs,2029-07-23T00:00:00.000Z,1088,1087.80493378,1,2,9,0,0,2026-07-31T00:00:00.000Z!fsrs,2028-09-01T15:40:06.042Z,812,812.23824198,1,2,9,0,0,2026-06-12T15:40:06.042Z!fsrs,2029-10-20T00:00:00.000Z,1149,1148.84272749,1,2,9,0,0,2026-08-28T00:00:00.000Z-->

Scala supports {@{_optional_ end markers}@} to {@{mark the end of a scope}@}. It must have {@{the same indentation as the opening keyword}@}. The end marker has the syntax {@{`end <name or keyword>`}@}, using {@{`<name>` if the scope is named \(e.g. classes, functions, etc.\)}@} or {@{repeat the starting keyword if not}@}. <!--SR:!fsrs,2030-03-29T00:00:00.000Z,1275,1274.63302429,1,2,9,0,0,2026-10-01T00:00:00.000Z!fsrs,2029-11-24T00:00:00.000Z,1180,1179.83367202,1,2,9,0,0,2026-09-01T00:00:00.000Z!fsrs,2030-03-04T00:00:00.000Z,1256,1255.75476993,1,2,9,0,0,2026-09-25T00:00:00.000Z!2027-07-07,519,399!fsrs,2029-01-20T00:00:00.000Z,858,857.72656793,1,2,9,0,0,2026-09-15T00:00:00.000Z!2027-05-12,471,390-->

## syntax

### identifiers

In Scala, {@{identifier names}@} are {@{much more relaxed}@} compared to {@{most other programming languages}@}. An identifier can {@{start with a letter \(`_` is also a letter\) or symbols}@}. Then it can be followed by {@{any combination of letters, symbols, or digits}@}. <!--SR:!2027-06-29,512,399!2027-07-16,527,399!2027-07-13,525,399!2027-04-27,456,390!2027-05-20,479,390-->

### infix notation

Normally, to {@{call a function}@}, you use the syntax {@{`a.f(...)`}@}, known as {@{the _dot notation_}@}. If your function {@{accepts exactly 1 argument `b`}@}, you can opt to use the syntax {@{`a f b`}@}, known as {@{the _infix notation_}@}, to call the function. To do so, {@{prepend `infix` before `def` in the function definition}@}. <!--SR:!2027-05-09,468,390!2027-07-19,529,399!2027-07-05,518,399!2027-06-16,500,399!2027-07-26,536,399!2027-07-24,534,399!2027-05-13,472,390-->

Since {@{identifier names in Scala}@} is {@{much more relaxed}@}, this, coupled with {@{infix notation}@}, allows you to {@{"overload" operators}@}. <!--SR:!2027-06-07,494,399!2027-05-23,479,390!2027-05-22,478,390!2027-05-08,467,390-->

With {@{infix notation}@}, this is {@{ambiguity with _precedence_}@}. In Scala, {@{the precedence of an infix function call}@} is based on {@{the _first_ character of the infix function name}@}. Starting from {@{the highest priority \(parenthesized first\)}@}, we have {@{any other special characters not listed below}@}, then {@{precedence rules for common operators similar to other programming languages}@} \({@{multiply, divide, modulo}@} &gt; {@{addition, subtraction}@} &gt; {@{colon \(`:`\)}@} &gt; {@{equality and inequality}@} &gt; {@{comparison}@} &gt; {@{and &gt; xor &gt; or}@}\), and finally {@{all other letters \(including `_`\)}@}. <!--SR:!2027-07-10,522,399!2027-05-03,462,390!2027-07-11,523,399!2027-05-03,462,390!2027-07-12,524,399!2027-06-19,503,399!2027-06-16,500,399!2027-07-19,530,399!2027-07-17,528,399!2027-05-05,464,390!2027-05-28,484,390!fsrs,2030-03-29T00:00:00.000Z,1306,1306.02828199,1,2,9,0,0,2026-08-31T00:00:00.000Z!2027-04-28,457,390!2027-07-03,516,399-->

## code organization

Scala structures {@{code into a hierarchical namespace}@} called {@{_packages_}@}. {@{A package declaration}@} at {@{the top of a source file}@} determines {@{the fully qualified name of every class or object}@} defined in that file. <!--SR:!2028-09-10,864,449!2028-09-13,867,449!2028-10-01,885,449!2028-11-01,913,449!2028-10-29,913,449-->

### packages

> [!example] __packages__
>
> {@{The `Hello` object}@} resides in {@{the package `ppl.examples`}@}.
>
> ```Scala
> package ppl.examples
>
> object Hello { /* ... */ }
> ```
>
> It can be {@{referenced elsewhere}@} by {@{its full name}@}:
>
> ```shell
> scala ppl.examples.Hello
> ```
<!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

{@{_Packages_}@} therefore provide a way to {@{avoid naming collisions}@} and to {@{group related functionality}@}. <!--SR:!2028-09-03,854,449!2028-10-19,903,449!2028-09-19,873,449-->

### imports

When {@{a class}@} is defined {@{in a different package}@}, you may refer to it either with {@{its fully qualified name}@} or by {@{importing it into the current scope}@}. <!--SR:!2028-10-17,901,449!2028-10-06,890,449!2028-09-26,880,449!2028-06-29,791,435-->

> [!example] __imports__
>
> When {@{a class}@} is defined {@{in a different package}@}, you may refer to it either with {@{its fully qualified name}@} or by {@{importing it into the current scope}@}.
>
> ```Scala
> val r = ppl2.Rational(1, 2)          // full qualification
> ```
>
> or
>
> ```Scala
> import ppl2.Rational
> val r = Rational(1, 2)                // after import
> ```
<!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

There are {@{several forms}@} of imports: <!--SR:!2028-09-02,853,449-->

- __Named imports__ ::@:: – Bring specific members into scope. <p> - only `Rational`: `import ppl2.Rational           // only Rational` <br/> - both `Rational` and `Hello`: `import ppl2.{Rational, Hello} // both Rational and Hello` <!--SR:!2028-07-18,807,440!2028-11-22,934,449-->
- __Wildcard imports__ ::@:: – Bring all members of a package or object. <p> - all in package `ppl2`: `import ppl2.*                  // all in package ppl2` <!--SR:!2028-10-24,908,449!2028-11-14,926,449-->

Imports may target either {@{packages}@} or {@{singleton objects}@}. <!--SR:!2028-05-29,784,440!2028-08-24,847,440-->

### automatic imports

{@{Certain namespaces}@} are {@{implicitly imported}@} into every Scala program, eliminating {@{the need for explicit statements}@}: \(annotation: 3 items: {@{`package scala`, `package java.lang`, `object scala.Predef`}@}\) <!--SR:!2028-04-23,751,435!2028-10-07,891,449!2028-05-31,785,440!2028-07-16,808,440-->

- `package scala` ::@:: – Core language types and utilities (e.g., `Int`, `Boolean`). <!--SR:!2028-05-02,759,435!2028-07-21,813,440-->
- `package java.lang` ::@:: – Java’s base classes (e.g., `Object`). <!--SR:!2028-07-22,814,440!2028-06-30,792,435-->
- `object scala.Predef` ::@:: – Standard library helpers (`require`, `assert`, etc.). <!--SR:!2028-08-23,846,449!2028-07-31,820,440-->

Examples of fully qualified names:

| Symbol    | Qualified name         |
| --------- | ---------------------- |
| `Int`     | `scala.Int`            |
| `Boolean` | `scala.Boolean`        |
| `Object`  | `java.lang.Object`     |
| `require` | `scala.Predef.require` |
| `assert`  | `scala.Predef.assert`  |

{@{These implicit imports}@} ensure that {@{the most common types and functions}@} are {@{always available without cluttering source files}@}. <!--SR:!2028-08-06,829,449!2028-09-28,879,449!2028-11-09,921,449-->

## runtime

Scala runs on {@{the Java Virtual Machine \(JVM\)}@}, which {@{provides platform independence and access to a vast ecosystem of Java libraries}@}. Scala code is {@{compiled into Java bytecode}@}, allowing {@{seamless interoperability with Java code}@}. <!--SR:!2028-06-04,789,440!2028-05-20,776,440!2028-07-02,794,440!2028-10-07,888,449-->

### dynamic binding

{@{Object-oriented languages}@}, including Scala, employ {@{_dynamic method dispatch_ (also called _late binding_)}@} to determine {@{which implementation of a method is executed at runtime}@}. When {@{a call such as `obj.method(args)`}@} is made, {@{the actual code that runs}@} depends on {@{the concrete type of `obj`}@}, not {@{merely its declared static type}@}. <!--SR:!2028-10-23,907,449!2028-10-05,889,449!2028-08-13,833,449!2028-09-29,880,449!2028-07-14,806,440!2028-08-26,849,449!2028-11-04,916,449-->

> [!example] __dynamic binding__
>
> Compare {@{these 2 examples}@}:
>
> ```Scala
> val xx: IntSet = Empty
> xx.contains(1)
> ```
>
> ```Scala
> val xx: IntSet = NonEmpty(7, Empty, Empty)
> xx.contains(7)
> ```
>
> {@{A stepwise expansion}@} illustrates {@{dynamic dispatch}@}. Thus, regardless of {@{the static type of the expression}@} is {@{`IntSet`}@}, {@{the runtime dispatch}@} chooses {@{different implementations}@} depending on {@{its actual type at runtime}@}. <!--SR:!2028-08-22,845,435!2028-06-10,794,440!2028-06-01,786,440!2028-10-17,901,449!2028-10-24,905,449!2028-06-10,794,440!2028-05-24,779,440!2028-05-28,783,440-->

{@{Dynamic dispatch}@} can be viewed as {@{a form of _polymorphism_}@} that parallels {@{higher-order functions}@}: <!--SR:!2028-04-14,743,435!2028-06-27,789,435!2028-11-11,923,449-->

- __Objects in terms of functions__ ::@:: – A method can be represented by a function value; passing an object's behavior is equivalent to passing a function reference. <!--SR:!2027-10-07,552,415!2028-04-22,751,435-->
- __Functions in terms of objects__ ::@:: – Conversely, a function that accepts other functions as parameters can be reinterpreted as an object whose methods embody those functions. <!--SR:!2028-08-25,848,449!2028-10-21,905,449-->

{@{Both paradigms}@} rely on {@{_late resolution_}@}: {@{the actual code executed}@} is decided {@{at runtime rather than compile time}@}. {@{This correspondence}@} suggests that one could {@{implement an object-oriented hierarchy}@} using {@{only higher-order functions}@} \(e.g., by {@{encoding dispatch tables}@}\) and vice versa, illustrating {@{the deep equivalence}@} between {@{object-based and functional abstractions}@} in Scala. <!--SR:!2028-08-23,846,449!2028-08-05,825,440!2028-10-30,914,449!2028-09-24,875,449!2028-09-07,858,449!2028-08-12,832,449!2028-09-28,882,449!2028-11-15,927,449!2028-07-20,809,440!2028-10-19,903,449-->

### type erasure

In {@{many statically typed languages}@}, {@{the _type parameters_ used in generic definitions}@} do not {@{influence how a program is executed at runtime}@}. Before {@{the interpreter or virtual machine}@} {@{evaluates the code}@}, {@{all type information}@} is discarded—a process known as {@{__type erasure__}@}. Consequently, {@{the compiled bytecode}@} contains only {@{the concrete operations required for execution}@}; {@{the generic structure}@} is represented by {@{its non-generic skeleton}@}. <!--SR:!2028-05-23,778,440!2028-05-19,775,440!2028-11-16,928,449!2028-04-21,749,435!2028-07-03,795,440!2028-10-07,891,449!2028-11-17,929,449!2028-07-01,793,435!2028-08-31,854,449!2028-11-14,926,449!2028-09-13,867,449-->

Languages such as {@{Java, Scala, Haskell, and OCaml}@} rely on type erasure to keep {@{their runtime systems lightweight}@}. For example, {@{a `List[Int]` and a `List[String]`}@} are both {@{compiled to the same underlying class structure (`List`) at runtime}@}; only {@{the compile-time type checker}@} {@{distinguishes between them}@}. <!--SR:!2028-10-31,915,449!2028-09-08,859,449!2028-09-01,852,449!2028-08-18,841,449!2028-05-01,759,435!2028-05-11,768,440-->

Some languages maintain {@{_reified_ generics}@}, preserving {@{type information after compilation}@} so that it can {@{influence execution}@}. {@{C++, C#, and F#}@} are notable examples: they allow generic types to participate in {@{reflection, dynamic dispatch, or runtime checks}@}, which can {@{alter control flow or data representation}@}. <!--SR:!2028-10-12,893,449!2028-07-15,807,440!2028-05-30,785,440!2028-09-21,875,449!2028-08-23,846,440!2028-10-29,910,449-->

Thus, while type parameters provide {@{powerful compile-time guarantees}@} in Scala and similar languages, their presence is {@{largely invisible at runtime due to erasure}@}. This design choice simplifies {@{the virtual machine}@} but limits {@{certain metaprogramming capabilities that rely on runtime type inspection}@}. <!--SR:!2028-11-02,917,449!2028-09-19,873,449!2028-08-29,849,449!2028-10-30,914,449-->

## libraries

### Scala documentation

{@{The Scala standard library}@} is {@{a web-based API reference}@}. {@{The current documentation}@} can be accessed at: {@{<https://scala-lang.org/api/current>}@} <!--SR:!2028-06-08,792,440!2028-04-18,746,435!2028-06-01,786,440!2028-11-04,919,449-->

Here developers can browse {@{package hierarchies, view class and method signatures, and read explanatory notes}@}, facilitating effective use of {@{the language's rich set of libraries}@}. <!--SR:!2028-08-08,828,449!2028-09-28,879,449-->

### cons

In {@{functional programming}@} {@{the canonical immutable sequence}@} is {@{the _cons-list_}@}: {@{a singly linked structure}@} built from {@{an empty list `Nil` and a recursive constructor `Cons`}@}: <!--SR:!2028-04-24,752,435!2028-09-24,875,449!2028-07-18,807,440!2028-08-17,840,449!2028-06-04,789,440-->

- `Nil` ::@:: – represents the empty list. <!--SR:!2028-09-25,879,449!2028-10-25,906,449-->
- `Cons` ::@:: – packages an element together with another list (its "tail"). <!--SR:!2028-10-06,890,449!2028-11-11,923,449-->

Because {@{every `Cons` node}@} contains only {@{references to its head \(the first element\) and tail \(the remaining elements\)}@}, lists can be {@{constructed, deconstructed, and traversed purely}@} through {@{recursion without mutation}@}. <!--SR:!2028-04-17,745,435!2028-11-15,927,449!2028-05-17,773,440!2028-06-05,790,440-->

> [!example] __`List` construction using `Cons`__
>
> This use of {@{`List`}@}
>
> ```Scala
> List(1, 2, 3)
> ```
>
> expands to
>
> ```Scala
> Cons(1, Cons(2, Cons(3, Nil())))
> ```
>
> {@{A nested list}@} such as {@{`List(List(true, false), List(3))`}@} becomes
>
> ```Scala
> Cons(
>   Cons(true, Cons(false, Nil())),
>   Cons(
>     Cons(3, Nil()),
>     Nil()
>   )
> )
> ```
<!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

{@{These expansions}@} highlight how {@{each element is wrapped in a `Cons`}@}, with {@{the final cell being `Nil`}@}. <!--SR:!2028-10-13,894,449!2028-06-11,795,440!2028-08-31,851,449-->

{@{A typical Scala representation}@} of {@{an integer list using cons-lists}@} might look like this: <!--SR:!2028-09-07,861,449!2028-06-09,793,440-->

> [!example] __`IntList` definition using `Cons`__
>
> {@{A typical Scala representation}@} of {@{an integer list using cons-lists}@} might look like this:
>
> ```Scala
> package ppl3
>
> trait IntList                     // common supertype for all lists
>
> class Cons(val head: Int, val tail: IntList) extends IntList
> class Nil() extends IntList          // sentinel for the empty list
> ```
<!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

Under {@{this hierarchy}@}, {@{any value of type `IntList`}@} is either: \(annotation: 2 items: {@{`Nil`, `Cons`}@}\) <!--SR:!2028-11-01,913,449!2028-11-04,916,449!2028-08-19,842,449-->

- an instance of `Nil`, ::@:: denoting the empty sequence, or <!--SR:!2028-08-22,845,449!2028-05-25,780,440-->
- an instance of `Cons`, ::@:: carrying a head element (`head`) and a recursive tail (`tail`). <!--SR:!2028-11-03,915,449!2028-08-24,844,449-->

{@{The immutability of the data structure}@} is guaranteed by making {@{all fields `val`s (read-only) and by never providing mutation methods}@}. {@{This simple algebraic type definition}@} forms {@{the backbone of many functional algorithms}@}—{@{folds, maps, filters}@}—that rely on {@{structural recursion over cons-lists}@}. <!--SR:!2028-07-12,801,440!2028-06-09,793,440!2028-10-31,915,449!2028-10-15,899,449!2028-05-29,784,440!2028-08-03,823,440-->

### tuples

{@{A two-element pair `(x, y)`}@} is syntactic sugar for {@{a tuple of type `Tuple2[T1, T2]`}@}. {@{The tuple expression `(e1, e2)`}@} is equivalent to {@{the constructor call `scala.Tuple2(e1, e2)`}@}. The pattern {@{extends to more elements}@}: {@{the expression `(p1, ..., pN)`}@} expands to {@{`scala.TupleN(p1, ..., p2)`}@}. For {@{small tuples (up to 22 elements)}@}, Scala provides {@{the type aliases `TupleN` and the corresponding case classes}@}: <!--SR:!2028-09-08,862,449!2028-05-25,780,440!2028-07-16,808,440!2028-04-29,757,435!2028-09-24,875,449!2028-09-18,869,449!2028-08-25,848,449!2028-11-09,921,449!2028-10-18,899,449-->

> [!example] __tuples__
>
> For {@{small tuples (up to 22 elements)}@}, Scala provides {@{the type aliases `TupleN` and the corresponding case classes}@}:
>
> ```Scala
> case class Tuple2[+T1, +T2](_1: T1, _2: T2)
> ```
<!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

{@{The fields of a tuple}@} are {@{accessed through the names `_1`, `_2`, etc.}@}: <!--SR:!2028-11-09,921,449!2028-07-25,814,440-->

> [!example] __tuple fields__
>
> {@{The fields of a tuple}@} are {@{accessed through the names `_1`, `_2`, etc.}@}:
>
> ```Scala
> val label = pair._1
> val value = pair._2
> ```
<!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

{@{Pattern matching}@} on tuples is usually {@{preferred for readability}@}. <!--SR:!2028-09-18,872,449!2028-09-08,859,449-->

#### tuple as the only function argument

Scala distinguishes between {@{functions that take two or more separate arguments}@} and those that {@{take a single tuple argument}@}: <!--SR:!2028-07-27,816,440!2028-09-03,854,449-->

- `f: (T, T) => Boolean` ::@:: – a function expecting two parameters. <!--SR:!2028-08-06,829,449!2028-08-12,835,449-->
- `g: ((T, T)) => Boolean` ::@:: – a function whose single parameter is a pair. <!--SR:!2028-08-24,844,449!2028-09-12,863,449-->

The compiler accepts {@{both calling syntaxes for the latter}@}, while the former {@{must be called with separate arguments}@}. For example: <!--SR:!2028-10-20,901,449!2028-10-24,908,449-->

> [!example] __calling functions with tuple as the only function argument__
>
> The compiler accepts {@{both calling syntaxes for the latter}@}, while the former {@{must be called with separate arguments}@}. For example:
>
> ```Scala
> val g: ((Int, Int)) => Boolean = _ => true
> g((0, 1))   // correct and formal
> g(0, 1)     // also compiles
>
> val f: (Int, Int) => Boolean = _ > _
> f(0, 1)     // correct
> f((0, 1))   // does NOT compile
> ```
<!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

### options

In Scala {@{the type `Option[+A]`}@} is {@{a container that may or may not hold a value of type `A`}@}. It is defined as {@{an abstract sealed class with two concrete subclasses}@}: <!--SR:!2028-11-08,920,449!2028-09-17,868,449!2028-11-12,924,449-->

> [!example] __`Option`__
>
> In Scala {@{the type `Option[+A]`}@} is {@{a container that may or may not hold a value of type `A`}@}. It is defined as {@{an abstract sealed class with two concrete subclasses}@}:
>
> ```Scala
> sealed abstract class Option[+A]
> case class Some[A](value: A) extends Option[A]
> object None extends Option[Nothing]
> ```
<!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

{@{An instance of `Option`}@} represents {@{the presence (`Some`) or absence (`None`) of a value}@}, thereby {@{avoiding null references}@}. Because `Option` is {@{an algebraic data type}@}, it can be {@{pattern-matched safely}@}: <!--SR:!2028-09-03,854,449!2028-09-05,856,449!2028-05-17,773,440!2028-06-10,794,440!2028-08-01,821,440-->

> [!example] __pattern matching on `Option`__
>
> Because `Option` is {@{an algebraic data type}@}, it can be {@{pattern-matched safely}@}:
>
> ```Scala
> def describe(opt: Option[Int]): String = opt match {
>   case Some(n) => s"The number is $n"
>   case None    => "No number provided"
> }
> ```
<!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

{@{The standard library}@} supplies {@{numerous combinators (`map`, `flatMap`, `getOrElse`, etc.)}@} that let callers manipulate {@{the contained value when it exists while propagating absence otherwise}@}. This design makes {@{optional values explicit}@}, enabling {@{more robust and expressive code}@}. <!--SR:!2028-08-10,830,449!2028-10-21,905,449!2028-08-15,838,449!2028-09-11,862,449!2028-08-13,836,449-->

### pre-definitions

The Scala {@{`Predef` object}@} provides {@{definitions that are accessible without explicit quantification}@}. They contain {@{useful utilities}@}. <!--SR:!2027-06-24,508,399!2027-05-17,476,390!2027-07-15,526,399-->

#### checking

Scala provides {@{several functions}@} to check {@{preconditions, assertions, and more}@}. They {@{throw an error \(but of a different type\)}@} when {@{a condition fails}@}, optionally with {@{an error message}@}. They are used {@{in different situations}@}. <!--SR:!2027-05-26,482,390!2027-05-14,473,390!2027-05-16,475,390!2027-07-22,532,399!2027-05-02,461,390!2027-05-11,470,390-->

{@{Preconditions}@} are used to {@{ensure arguments to a class or function}@} satisfies {@{certain constraints}@}. The syntax is {@{`require(<precondition>[, <message>])`}@}. It throws {@{`IllegalArgumentException`}@} if {@{`<precondition>` is false}@}. <!--SR:!2027-06-22,506,399!2027-07-25,535,399!2027-05-15,474,390!2027-06-21,505,399!2027-07-15,526,399!2027-05-12,471,390-->

{@{Assertions}@} are used to {@{ensure a condition}@} is {@{satisfied in a general context}@}. The syntax is {@{`assert(<assertion>[, <message>])`}@}. It throws {@{`AssertionError`}@} if {@{`<assertion>` is false}@}. <!--SR:!2027-07-20,530,399!2027-04-24,453,390!2027-07-13,524,399!2027-05-20,479,390!2027-05-17,476,390!2027-06-28,512,399-->

## philosophy

### pure object-orientation

{@{A language}@} is deemed {@{_purely object-oriented_}@} when {@{every value that can appear at runtime is an instance of a class}@}. In {@{such a system}@}, {@{even seemingly primitive values}@} are {@{objects whose types are defined as classes}@}. Scala appears to {@{violate this rule superficially}@} because it offers {@{primitives (`Int`, `Boolean`) and first-class functions}@}, yet a closer examination reveals that these too are {@{_conceptually_ class instances}@}, only that {@{the _runtime_ representation is different for efficiency}@}. <!--SR:!2028-04-17,746,435!2028-06-09,793,440!2028-09-06,859,449!2028-07-19,811,440!2028-11-17,929,449!2028-04-18,747,435!2028-11-03,915,449!2028-10-30,911,449!2028-07-15,807,440!2028-07-11,803,435-->

Scala _conceptually_ treats {@{the familiar types `scala.Int` and `scala.Boolean`}@} like {@{any other user-defined class}@}: they reside in {@{the package `scala`}@}. For {@{performance reasons}@}, the compiler maps {@{these classes to JVM primitives (`int`, `boolean`) when emitting bytecode}@}. Nevertheless, from {@{a type-system perspective}@} they are {@{ordinary classes with methods such as `+`, `-`, and logical operators}@}. <!--SR:!2028-10-18,902,449!2028-07-24,816,440!2028-10-11,895,449!2028-11-05,917,449!2028-04-17,746,435!2028-09-02,856,449!2028-09-20,871,449-->

> [!example] __idealized `scala.Boolean`__
>
> If we strip away {@{the JVM optimisations}@}, a Boolean can be {@{defined purely in Scala}@}:
>
> ```Scala
> abstract class Boolean extends AnyVal {
>   def ifThenElse[T](t: => T, e: => T): T
>   def &&(x: => Boolean): Boolean = ifThenElse(x, false)
>   def ||(x: => Boolean): Boolean = ifThenElse(true, x)
>   // ... other logical operators ...
> }
> ```
>
> {@{Concrete constants}@} are represented as {@{singleton objects}@}:
>
> ```Scala
> object true extends Boolean { def ifThenElse[T](t: => T, e: => T) = t }
> object false extends Boolean{ def ifThenElse[T](t: => T, e: => T) = e }
> ```
<!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

This construction shows that {@{the logical connectives}@} are {@{merely methods on a class}@}; {@{no primitive boolean type}@} is required. Indeed, using Scala's {@{extension syntax}@}, one can add {@{an implication operator to the idealized Boolean}@}: <!--SR:!2028-10-26,907,449!2028-08-19,842,440!2028-08-13,833,449!2028-10-16,900,449!2028-09-18,872,449-->

> [!example] __idealized `scala.Boolean` with new operators__
>
> Indeed, using Scala's {@{extension syntax}@}, one can add {@{an implication operator to the idealized Boolean}@}:
>
> ```Scala
> extension (x: Boolean)
>   def ==> (y: Boolean) = x.ifThenElse(y, true)
> ```
>
> {@{The semantics}@} follow {@{classical logic}@}: if {@{`x` is true then `y` must be true}@}; otherwise {@{(`x` false) any value of `y` satisfies the implication}@}. <!--SR:!2028-09-14,865,449!2028-05-16,772,440!2028-07-21,810,440!2028-11-17,929,449!2028-10-21,905,449!2028-10-27,908,449-->

<!-- markdownlint MD028 -->

> [!example] __`scale.Int`__
>
> {@{The class `scala.Int`}@} declares {@{a rich set of arithmetic and bit-wise operations}@}:
>
> ```Scala
> class Int {
>   def +(that: Double): Double
>   def +(that: Float):  Float
>   def +(that: Long):   Long
>   def +(that: Int):    Int      // similarly for -, *, /, %
>   def <<(cnt: Int):   Int       // also >>, >>> *
>   def &(that: Long):  Long
>   def &(that: Int):   Int       // also |, ^
>   // comparison operators ...
> }
> ```
>
> Scala compiles {@{these to native machine instructions}@}. In principle, the class could be {@{re-implemented from first principles without resorting to JVM primitives}@}. <!--SR:!2028-11-21,933,449!2028-10-14,898,449!2028-10-29,913,449!2028-09-23,874,449-->

For example, to represent {@{nonnegative integers without using `scala.Int`}@}, we can define {@{an abstract class `Nat` \(natural numbers\)}@} and have {@{two concrete subclasses `Zero` and `Succ`}@}. The construction is {@{the same as that used in the Peano axioms}@}, just {@{translated to Scala}@}. This illustrates that even {@{seemingly primitive types}@} can be expressed as {@{ordinary classes with method definitions}@}. <!--SR:!2028-05-03,760,435!2028-10-19,903,449!2028-05-08,765,440!2028-08-28,848,449!2028-04-26,754,435!2028-11-21,933,449!2028-11-17,929,449-->

{@{This purely object-oriented construction}@} demonstrates how {@{numeric types, usually treated as primitives for efficiency}@}, can be expressed {@{entirely in terms of classes and objects}@}. It also reinforces the principle that {@{Scala's type system is fully expressive enough}@} to model {@{any data structure without leaving the realm of objects}@}. <!--SR:!2028-08-24,847,440!2028-11-23,935,449!2028-08-12,835,440!2028-10-15,899,449!2028-07-15,807,440-->

#### functions as objects

In Scala {@{every value is an object}@}, and this extends to {@{first-class functions}@}. {@{A function from a type `T1` to a type `R`}@} is represented by {@{the _function class_ `scala.Function1[-T1, +R]`}@}. {@{The arrow notation (`=>`)}@} is merely {@{syntactic sugar for this trait}@}: <!--SR:!2028-10-10,894,449!2028-08-31,854,440!2028-04-28,756,435!2028-10-09,890,449!2028-08-31,851,449!2028-09-14,868,449-->

> [!example] __`Function1` definition__
>
> {@{A function from a type `T1` to a type `R`}@} is represented by {@{the _function class_ `scala.Function1[-T1, +R]`}@}. {@{The arrow notation (`=>`)}@} is merely {@{syntactic sugar for this trait}@}:
>
> ```Scala
> package scala
> trait Function1[-T1, +R] {
>   def apply(x: T1): R
> }
> ```
<!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

{@{The single abstract method `apply`}@} makes the function {@{callable with the familiar parentheses syntax}@}. It can also be used to {@{make any type, even non-function types, callable}@}. {@{A function application}@} {@{`f(a, b)`}@} becomes: <!--SR:!2028-09-30,881,449!2028-10-14,898,449!2028-09-08,862,449!2028-10-31,912,449!2028-11-17,932,460-->

> [!example] __function application__
>
> {@{The single abstract method `apply`}@} makes the function {@{callable with the familiar parentheses syntax}@}. It can also be used to {@{make any type, even non-function types, callable}@}. {@{A function application}@} {@{`f(a, b)`}@} becomes:
>
> ```Scala
> f.apply(a, b)
> ```
<!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

{@{Additional arity-specific traits}@}—{@{`Function2[-T1, -T2, +R]`, `Function3[-T1, -T2, -T3, +R]`, and so forth}@}—are defined {@{analogously for functions that take more parameters}@}. <!--SR:!2028-10-26,910,449!2028-07-21,813,440!2028-08-29,852,449-->

{@{An anonymous lambda}@} such as {@{`(x: Int) => x * x`}@} is translated {@{by the compiler into an instance of the appropriate function trait}@}: <!--SR:!2028-11-21,933,449!2028-05-26,781,440!2028-11-12,924,449-->

> [!example] __anonymous lambda__
>
> {@{An anonymous lambda}@} such as {@{`(x: Int) => x * x`}@} is translated {@{by the compiler into an instance of the appropriate function trait}@}:
>
> ```Scala
> new Function1[Int, Int] {
>   def apply(x: Int): Int = x * x
> }
> ```
<!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

{@{This generated class}@} can itself be viewed as {@{a local anonymous class defined inside a block}@}: <!--SR:!2028-09-15,869,449!2028-06-30,792,435-->

> [!example] __desugared anonymous lambda__
>
> {@{This generated class}@} can itself be viewed as {@{a local anonymous class defined inside a block}@}:
>
> ```Scala
> {
>   class $anonfun() extends Function1[Int, Int] {
>     def apply(x: Int) = x * x
>   }
>   new $anonfun()
> }
> ```
<!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

{@{The `$anonfun` name}@} is {@{an internal placeholder}@}; the compiler typically generates {@{a unique identifier for each anonymous function}@}. At {@{runtime}@} this object behaves {@{like any other Scala object}@}: it can be {@{stored, passed around, and invoked via `apply`}@}. <!--SR:!2028-08-16,836,449!2028-08-30,853,449!2028-06-30,789,440!2028-11-05,917,449!2028-09-05,859,449!2028-10-11,895,449-->

Because {@{functions are objects}@}, they inherit {@{all traits of ordinary classes}@}—such as {@{`equals`, `hashCode`, and `toString`}@}—and can participate in {@{generic type parameterization}@}. {@{This uniform treatment}@} underpins {@{many Scala features}@}: {@{higher-order functions, implicit conversions}@}, and {@{pattern matching on function types}@} all rely on the fact that {@{a lambda}@} is an instance of {@{a concrete class implementing `Function1`}@}. <!--SR:!2028-09-24,878,449!2028-10-11,895,449!2028-11-06,921,449!2028-10-27,911,449!2028-09-15,869,449!2028-10-08,892,449!2028-11-01,916,449!2028-08-30,852,449!2028-08-26,849,440!2028-10-03,887,449-->

#### methods to functions

{@{A _method_}@} declared inside {@{a class or trait}@}—e.g., {@{`def f(x: Int): Boolean`}@}—is {@{not itself a first-class value}@}. However, Scala automatically {@{lifts such methods to function values}@} when they are {@{passed as arguments or used without application}@}: <!--SR:!2028-10-24,905,449!2028-11-19,931,449!2028-09-22,876,449!2028-05-13,770,440!2028-09-07,861,449!2028-10-30,911,449-->

> [!example] __eta-expansion__
>
> Scala automatically {@{lifts such methods to function values}@} when they are {@{passed as arguments or used without application}@}:
>
> ```Scala
> fixedPoint(f)(42)
> ```
>
> {@{The compiler}@} inserts {@{the conversion}@}
>
> ```Scala
> (x: Int) => f(x)
> ```
>
> which expands to {@{an instance of `Function1`}@}:
>
> ```Scala
> new Function1[Int, Boolean] {
>   def apply(x: Int): Boolean = f(x)
> }
> ```
<!--SR:!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

{@{This implicit "eta-expansion" \(terminology used by Scala\)}@} allows {@{methods to be treated seamlessly as functions in higher-order contexts}@}. <!--SR:!2028-07-23,815,440!2028-11-04,919,449-->
