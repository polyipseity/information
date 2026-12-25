---
aliases:
  - Java basic
  - Java basics
tags:
  - flashcard/active/special/academia/HKUST/COMP_1029J/basics
  - language/in/English
---

# Java basics

```Python
# pytextgen generate module
# import ../../../../scripts/utility.py.md
```

## basics

- comment :@: A comment is either enclosed by `/*` and `*/` like `/* example */` or starts with `//` like `// example`. For the first one, the comment ends when the `*/` is first encountered. For the second one, the comment ends when the line ends. <!--SR:!2028-03-19,1173,350-->
- package :@: Packages are analogous to directories. The differences are that package names are more restricted and each package component is separated by `.` instead of `/`. One imports all the Java files in a package by `import a.package.*;`. More commonly, one imports a Java file, say `Example.java` in a package by `import a.package.Example;`. <!--SR:!2027-01-12,816,330-->
- spacing :@: Java ignores whitespace in most places. Whitespace are not ignored in some places, such as in strings `"This string has a space."` or before the names of method calls `. thisIsInvalidJavaCode()`. Usually whitespace are added before statements systematically, with more spaces per level of code block `{ /* code block */ }`. This is called indentation. <!--SR:!2031-09-15,2106,330-->
- statement :@: A Java program is a collection of statements. A statement can be multiline and ends with a semicolon `;`. A statement can also be a code block `{ /* code block */ }`, which is also a collection of statements itself. <!--SR:!2027-08-14,970,330-->

## variable

To assign a value or the result of an expression to a variable, use {@{`=`}@}: <!--SR:!2028-03-11,1166,350-->

```Java
variableName = 1 + 2;
```

One must {@{declare a variable, prefixed with the type of the variable, i.e. what the variable can hold}@}, before assigning things to it. Optionally, {@{one can declare a variable and assign to it}@} simultaneously: <!--SR:!fsrs,2033-11-30T00:00:00.000Z,2674,2673.56801605,1,2,10,0,0,2026-08-05T00:00:00.000Z!2028-07-28,1277,350-->

```Java
int anIntegerVariable; // `int` means the variable can hold integers
anIntegerVariable = 1 + 2;
String aStringVariable = "a string"; // variables can be declared and assigned simultaneously
```

Variable names are {@{case sensitive, cannot be keywords, cannot have some characters like spaces, and cannot begin with some characters like numbers}@}. <!--SR:!2027-03-22,862,330-->

## types

Below are common data types:

```Python
# pytextgen generate data
from asyncer import create_task_group
from itertools import chain
headers = "type", "description"
table = (
  ("`String`", "A piece of text. Example: `\"Hello\"`",),
  ("`boolean`", "Either true or false. Example: `true`, `false`",),
  ("`char`", "A single character. Example: `'a'`, `'3'`, `' '`",),
  ("`double`", "A floating point number with double precision (15 to 17 significant figures). One can effectively treat it as a decimal number for most purposes. Example: `42d`, `5.`, `6.29d`, `3.12D`, `3.14`",),
  ("`float`", "A floating point number with single precision (6 to 9 significant figures). One can effectively treat it as a decimal number for most purposes. Example: `42f`, `1.f`, `3.14f`, `9.20F`",),
  ("`int`", "An integer. Example: `42`",),
)
results = []
async with create_task_group() as tg:
  results.append(tg.soonify(memorize_table)(
    __env__.cwf_sects("2f02", "652a",),
    headers,
    table,
  ))
  results.append(tg.soonify(memorize_map)(
    __env__.cwf_sects(None, "3b1a", None,),
    items_to_map(*table),
  ))
return chain.from_iterable([r.value for r in results])
```

<!--pytextgen generate section="2f02"--><!-- The following content is generated at 2026-01-25T23:32:20.831872+08:00. Any edits will be overridden! -->

> | type      | description                                                                                                                                                                                      |
> | --------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
> | `String`  | A piece of text. Example: `"Hello"`                                                                                                                                                              |
> | `boolean` | Either true or false. Example: `true`, `false`                                                                                                                                                   |
> | `char`    | A single character. Example: `'a'`, `'3'`, `' '`                                                                                                                                                 |
> | `double`  | A floating point number with double precision (15 to 17 significant figures). One can effectively treat it as a decimal number for most purposes. Example: `42d`, `5.`, `6.29d`, `3.12D`, `3.14` |
> | `float`   | A floating point number with single precision (6 to 9 significant figures). One can effectively treat it as a decimal number for most purposes. Example: `42f`, `1.f`, `3.14f`, `9.20F`          |
> | `int`     | An integer. Example: `42`                                                                                                                                                                        |

<!--/pytextgen-->

<!--pytextgen generate section="652a"--><!-- The following content is generated at 2024-01-29T08:31:35.198780+08:00. Any edits will be overridden! -->

- _(begin)_→::@::←`String` <!--SR:!2028-06-26,1253,350!2027-07-12,976,350-->
- `String`→::@::←`boolean` <!--SR:!fsrs,2034-09-19T00:00:00.000Z,2884,2883.71307929,1,2,11,0,0,2026-10-27T00:00:00.000Z!2028-05-21,1223,350-->
- `boolean`→::@::←`char` <!--SR:!2028-08-05,1279,350!2028-10-29,1346,350-->
- `char`→::@::←`double` <!--SR:!2029-08-26,1474,310!2027-01-18,812,330-->
- `double`→::@::←`float` <!--SR:!2031-07-30,2069,330!fsrs,2034-03-23T00:00:00.000Z,2755,2755.16810621,1,2,10,0,0,2026-09-06T00:00:00.000Z-->
- `float`→::@::←`int` <!--SR:!2028-07-04,1161,310!2027-05-27,910,330-->
- `int`→::@::←_(end)_ <!--SR:!2028-04-21,1201,350!2031-08-04,2038,330-->

<!--/pytextgen-->

<!--pytextgen generate section="3b1a"--><!-- The following content is generated at 2024-02-01T11:50:25.871864+08:00. Any edits will be overridden! -->

- `String`:@:A piece of text. Example: `"Hello"` <!--SR:!2028-01-31,1135,350-->
- `boolean`:@:Either true or false. Example: `true`, `false` <!--SR:!2027-12-14,1098,350-->
- `char`:@:A single character. Example: `'a'`, `'3'`, `' '` <!--SR:!2028-09-27,1323,350-->
- `double`:@:A floating point number with double precision (15 to 17 significant figures). One can effectively treat it as a decimal number for most purposes. Example: `42d`, `5.`, `6.29d`, `3.12D`, `3.14` <!--SR:!fsrs,2034-11-21T00:00:00.000Z,2931,2930.87746186,1,2,11,0,0,2026-11-12T00:00:00.000Z-->
- `float`:@:A floating point number with single precision (6 to 9 significant figures). One can effectively treat it as a decimal number for most purposes. Example: `42f`, `1.f`, `3.14f`, `9.20F` <!--SR:!fsrs,2035-04-27T00:00:00.000Z,3046,3045.6781356,1,2,11,0,0,2026-12-24T00:00:00.000Z-->
- `int`:@:An integer. Example: `42` <!--SR:!2027-11-09,1071,350-->

<!--/pytextgen-->

### conversion

One cannot usually assign a value of a type to a variable {@{declared with a different type}@}: <!--SR:!fsrs,2034-09-01T00:00:00.000Z,2870,2870.21862705,1,2,11,0,0,2026-10-23T00:00:00.000Z-->

```Java
int anInteger = 3.14; // compilation error
float aFloat = 3.14; // compilation error
double aDouble = 3.14; // okay
```

In some circumstances, the value can be {@{implicitly converted to the type of the variable, since there is no loss of data}@}: <!--SR:!2034-01-14,2805,350-->

```Java
float aFloat = 3; // the `int` of value 3 is implicitly converted into a `float` of value 3
assert aFloat == 3;
```

If implicit conversion is disallowed, one can also {@{explicitly convert the value to the type of the variable, but with loss of data}@}: <!--SR:!2028-09-29,1324,350-->

```Java
int anInteger = (int) -3.14; // the `double` of value -3.14 is explicitly converted into an `int` of value 3
assert anInteger == 3;
```

{@{The above explicit conversion (annotation: `(int) -3.14`)}@} is called {@{casting}@}. A value can be {@{casted to any type without any compilation error}@}. However, only {@{casting that makes sense will not result in a runtime error}@}: <!--SR:!fsrs,2033-10-10T00:00:00.000Z,2639,2639.46974993,1,2,10,0,0,2026-07-20T00:00:00.000Z!fsrs,2027-11-06T00:00:00.000Z,397,396.77501923,1,2,3,0,0,2026-10-05T00:00:00.000Z!fsrs,2027-11-06T00:00:00.000Z,397,396.77501923,1,2,3,0,0,2026-10-05T00:00:00.000Z!fsrs,2027-11-06T00:00:00.000Z,397,396.77501923,1,2,3,0,0,2026-10-05T00:00:00.000Z-->

```Java
int anInteger = (int) -3.14; // no compilation error and runtime error
assert anInteger == 3;
int anInteger2 = (int) "-3.14"; // no compilation error; but a runtime error when you run it
```

## operators

The assignment operator {@{assigns a value to a variable}@}: <!--SR:!2028-03-05,1161,350-->

```Java
theAnswerToLifeTheUniverseAndEverything = 42
```

### arithmetic operators

Below are common arithmetic operators. {@{Round brackets \(`()`\)}@} have {@{the highest precedence \(very intuitive\)}@}. Operators higher in the list have {@{higher precedence}@}: <!--SR:!2028-02-10,698,413!2028-01-11,674,413!2027-11-24,634,413-->

```Python
# pytextgen generate data
from asyncer import create_task_group
from itertools import chain
headers = "operator", "description"
table = (
  (
    "`++` <br/> "
    "`--`",
    "increment a numerical variable by 1 <br/> "
    "decrement a numerical variable by 1",
  ),
  (
    "`*` <br/> "
    "`/` <br/> "
    "`%`",
    "multiplication <br/> "
    "division; if both operands are of integral types, then round-towards-zero division <br/> "
    "remainder; the resulting sign is the same as the dividend, i.e. the number before the operator",
  ),
  (
    "`+` <br/> "
    "`-`",
    "addition <br/> "
    "subtraction",
  ),
)
results = []
async with create_task_group() as tg:
  results.append(tg.soonify(memorize_table)(
    __env__.cwf_sects("93ab", "f21a",),
    headers,
    table,
  ))
  results.append(tg.soonify(memorize_map)(
    __env__.cwf_sects(None, "9cda", None,),
    items_to_map(*table),
  ))
return chain.from_iterable([r.value for r in results])
```

<!--pytextgen generate section="93ab"--><!-- The following content is generated at 2026-01-25T23:32:20.856129+08:00. Any edits will be overridden! -->

> | operator                | description                                                                                                                                                                                                  |
> | ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
> | `++` <br/> `--`         | increment a numerical variable by 1 <br/> decrement a numerical variable by 1                                                                                                                                |
> | `*` <br/> `/` <br/> `%` | multiplication <br/> division; if both operands are of integral types, then round-towards-zero division <br/> remainder; the resulting sign is the same as the dividend, i.e. the number before the operator |
> | `+` <br/> `-`           | addition <br/> subtraction                                                                                                                                                                                   |

<!--/pytextgen-->

<!--pytextgen generate section="f21a"--><!-- The following content is generated at 2025-09-21T20:03:36.998975+08:00. Any edits will be overridden! -->

- _(begin)_→::@::←`++` <br/> `--` <!--SR:!2028-01-15,677,413!2027-12-18,655,413-->
- `++` <br/> `--`→::@::←`*` <br/> `/` <br/> `%` <!--SR:!2028-02-17,705,413!2028-01-16,678,413-->
- `*` <br/> `/` <br/> `%`→::@::←`+` <br/> `-` <!--SR:!2027-12-17,654,413!2028-02-16,704,413-->
- `+` <br/> `-`→::@::←_(end)_ <!--SR:!2027-12-04,643,413!2027-12-06,644,413-->

<!--/pytextgen-->

<!--pytextgen generate section="9cda"--><!-- The following content is generated at 2025-09-21T20:03:37.027388+08:00. Any edits will be overridden! -->

- `++` <br/> `--`:@:increment a numerical variable by 1 <br/> decrement a numerical variable by 1 <!--SR:!2028-01-21,683,413-->
- `*` <br/> `/` <br/> `%`:@:multiplication <br/> division; if both operands are of integral types, then round-towards-zero division <br/> remainder; the resulting sign is the same as the dividend, i.e. the number before the operator <!--SR:!2028-01-10,673,413-->
- `+` <br/> `-`:@:addition <br/> subtraction <!--SR:!2028-02-23,710,413-->

<!--/pytextgen-->

### comparison operators

Below are common comparison operators, all of which returns {@{a `boolean` value}@}. {@{Round brackets \(`()`\)}@} have {@{the highest precedence \(very intuitive\)}@}. {@{The relational operators}@} have {@{higher precedence than the equality operators}@}, but otherwise {@{they have the same precedence}@}: <!--SR:!2028-08-11,1289,350!2028-01-03,667,413!2028-02-23,710,413!2028-02-22,709,413!2027-11-17,628,413!2027-12-05,643,413-->

```Python
# pytextgen generate data
from asyncer import create_task_group
from itertools import chain
headers = "operator", "description"
table = (
  ("`<`", "lesser than",),
  ("`>`", "greater than",),
  ("`<=`", "lesser than or equal to",),
  ("`>=`", "greater than or equal to",),
  ("`==`", "equal to",),
  ("`!=`", "not equal to",),
)
results = []
async with create_task_group() as tg:
  results.append(tg.soonify(memorize_table)(
    __env__.cwf_sects("bd23", "d123",),
    headers,
    table,
  ))
  results.append(tg.soonify(memorize_map)(
    __env__.cwf_sects(None, "cc23", None,),
    items_to_map(*table),
  ))
return chain.from_iterable([r.value for r in results])
```

<!--pytextgen generate section="bd23"--><!-- The following content is generated at 2026-01-25T23:32:20.880781+08:00. Any edits will be overridden! -->

> | operator | description              |
> | -------- | ------------------------ |
> | `<`      | lesser than              |
> | `>`      | greater than             |
> | `<=`     | lesser than or equal to  |
> | `>=`     | greater than or equal to |
> | `==`     | equal to                 |
> | `!=`     | not equal to             |

<!--/pytextgen-->

<!--pytextgen generate section="d123"--><!-- The following content is generated at 2024-01-30T13:35:46.651317+08:00. Any edits will be overridden! -->

- _(begin)_→::@::←`<` <!--SR:!2028-03-22,881,230!2027-11-04,1031,330-->
- `<`→::@::←`>` <!--SR:!2028-10-26,1347,350!2028-07-02,1251,350-->
- `>`→::@::←`<=` <!--SR:!2032-03-10,2204,330!2027-03-22,845,310-->
- `<=`→::@::←`>=` <!--SR:!fsrs,2035-04-27T00:00:00.000Z,3046,3045.6781356,1,2,11,0,0,2026-12-24T00:00:00.000Z!2028-10-16,1233,310-->
- `>=`→::@::←`==` <!--SR:!2030-10-03,1765,330!2028-09-28,938,210-->
- `==`→::@::←`!=` <!--SR:!2028-07-24,1274,350!fsrs,2033-03-31T00:00:00.000Z,2461,2461.17821278,1,2,10,0,0,2026-07-05T00:00:00.000Z-->
- `!=`→::@::←_(end)_ <!--SR:!2028-07-26,1274,350!2028-12-23,1389,350-->

<!--/pytextgen-->

<!--pytextgen generate section="cc23"--><!-- The following content is generated at 2024-01-30T13:35:46.690328+08:00. Any edits will be overridden! -->

- `<`:@:lesser than <!--SR:!2027-10-28,1059,350-->
- `>`:@:greater than <!--SR:!2028-03-01,1158,350-->
- `<=`:@:lesser than or equal to <!--SR:!2027-05-25,909,330-->
- `>=`:@:greater than or equal to <!--SR:!2028-07-04,1258,350-->
- `==`:@:equal to <!--SR:!2028-07-24,1269,350-->
- `!=`:@:not equal to <!--SR:!2027-09-26,1036,350-->

<!--/pytextgen-->

Do not mix up the equal to operator `==` and {@{the assignment operator `=`}@}. <!--SR:!2027-11-19,1076,350-->

Also, one cannot chain {@{comparison operators, like `2 <= aNumber <= 5`. [logic operators](#logic%20operators) are needed instead, like `2 <= aNumber && aNumber <= 5`}@}. <!--SR:!2027-01-21,816,330-->

### logic operators

Below are common logic operators, all of which {@{accept two booleans and return a boolean}@}. {@{Round brackets \(`()`\)}@} have {@{the highest precedence \(very intuitive\)}@}. Operators higher in the list have {@{higher precedence}@}: <!--SR:!fsrs,2034-03-06T00:00:00.000Z,2742,2741.5907219,1,2,10,0,0,2026-09-02T00:00:00.000Z!2027-12-01,641,413!2028-02-21,708,413!2028-01-14,676,413-->

```Python
# pytextgen generate data
from asyncer import create_task_group
from itertools import chain
headers = "operator", "description"
table = (
  ("`!`", "negate",),
  ("`&&`", "and",),
  ("<code>&#124;&#124;</code>", "or",),
)
results = []
async with create_task_group() as tg:
  results.append(tg.soonify(memorize_table)(
    __env__.cwf_sects("2856", "d882",),
    headers,
    table,
  ))
  results.append(tg.soonify(memorize_map)(
    __env__.cwf_sects(None, "ee13", None,),
    items_to_map(*table),
  ))
return chain.from_iterable([r.value for r in results])
```

<!--pytextgen generate section="2856"--><!-- The following content is generated at 2026-01-25T23:32:20.912410+08:00. Any edits will be overridden! -->

> | operator                  | description |
> | ------------------------- | ----------- |
> | `!`                       | negate      |
> | `&&`                      | and         |
> | <code>&#124;&#124;</code> | or          |

<!--/pytextgen-->

<!--pytextgen generate section="d882"--><!-- The following content is generated at 2024-02-20T14:26:40.998968+08:00. Any edits will be overridden! -->

- _(begin)_→::@::←`!` <!--SR:!2028-06-14,1241,350!2033-03-28,2594,350-->
- `!`→::@::←`&&` <!--SR:!fsrs,2032-12-30T00:00:00.000Z,2331,2331.42637051,1,2,10,0,0,2026-08-13T00:00:00.000Z!fsrs,2035-04-27T00:00:00.000Z,3046,3045.6781356,1,2,11,0,0,2026-12-24T00:00:00.000Z-->
- `&&`→::@::←<code>&#124;&#124;</code> <!--SR:!2028-07-06,1259,350!2028-05-16,1220,350-->
- <code>&#124;&#124;</code>→::@::←_(end)_ <!--SR:!2027-11-25,1083,350!fsrs,2033-05-04T08:21:36.710Z,2523,2523.08546647,1,2,10,0,0,2026-06-07T08:21:36.710Z-->

<!--/pytextgen-->

<!--pytextgen generate section="ee13"--><!-- The following content is generated at 2024-02-20T14:26:41.011968+08:00. Any edits will be overridden! -->

- `!`:@:negate <!--SR:!2027-08-19,1005,350-->
- `&&`:@:and <!--SR:!2028-01-10,1115,350-->
- <code>&#124;&#124;</code>:@:or <!--SR:!fsrs,2035-04-27T00:00:00.000Z,3046,3045.6781356,1,2,11,0,0,2026-12-24T00:00:00.000Z-->

<!--/pytextgen-->
