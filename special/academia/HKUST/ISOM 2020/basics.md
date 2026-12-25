---
aliases:
  - Python basic
  - Python basics
tags:
  - flashcard/active/special/academia/HKUST/ISOM_2020/basics
  - language/in/English
---

# Python basics

```Python
# pytextgen generate module
# import ../../../../scripts/utility.py.md
```

## operators

The operator precedence for the 3 types of operators introduced below is {@{[arithmetic operators](#arithmetic%20operators), [comparison operators](#comparison%20operators), and finally [logic operators](#logic%20operators)}@}. Note that this only considers operators mentioned below and not any others omitted. <!--SR:!2032-01-19,2136,406-->

### arithmetic operators

Below are common arithmetic operators. {@{Round brackets \(`()`\)}@} have {@{the highest precedence \(very intuitive\)}@}. Operators higher in the list have {@{higher precedence}@}: <!--SR:!2029-09-05,1436,362!2028-12-04,950,459!2028-12-21,967,459-->

```Python
# pytextgen generate data
from asyncer import create_task_group
from itertools import chain
headers = "operator", "description"
table = (
  ("`**`", "power",),
  (
    "`*` <br/> "
    "`/` <br/> "
    "`//` <br/> "
    "`%`",
    "multiplication <br/> "
    "division <br/> "
    "floor division <br/> "
    "remainder; the resulting sign is the same as the divider, i.e. the number after the operator",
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

<!--pytextgen generate section="93ab"--><!-- The following content is generated at 2026-01-25T23:32:21.136804+08:00. Any edits will be overridden! -->

> | operator                           | description                                                                                                                                           |
> | ---------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------- |
> | `**`                               | power                                                                                                                                                 |
> | `*` <br/> `/` <br/> `//` <br/> `%` | multiplication <br/> division <br/> floor division <br/> remainder; the resulting sign is the same as the divider, i.e. the number after the operator |
> | `+` <br/> `-`                      | addition <br/> subtraction                                                                                                                            |

<!--/pytextgen-->

<!--pytextgen generate section="f21a"--><!-- The following content is generated at 2025-09-21T20:03:37.135115+08:00. Any edits will be overridden! -->

- _(begin)_→::@::←`**` <!--SR:!2028-12-09,955,459!2028-12-02,948,459-->
- `**`→::@::←`*` <br/> `/` <br/> `//` <br/> `%` <!--SR:!2028-12-06,952,459!2028-12-19,965,459-->
- `*` <br/> `/` <br/> `//` <br/> `%`→::@::←`+` <br/> `-` <!--SR:!2028-12-15,961,459!2028-12-20,966,459-->
- `+` <br/> `-`→::@::←_(end)_ <!--SR:!2028-11-23,939,459!2028-11-26,942,459-->

<!--/pytextgen-->

<!--pytextgen generate section="9cda"--><!-- The following content is generated at 2025-09-21T20:03:37.106566+08:00. Any edits will be overridden! -->

- `**`:@:power <!--SR:!2028-11-14,930,459-->
- `*` <br/> `/` <br/> `//` <br/> `%`:@:multiplication <br/> division <br/> floor division <br/> remainder; the resulting sign is the same as the divider, i.e. the number after the operator <!--SR:!2028-11-24,940,459-->
- `+` <br/> `-`:@:addition <br/> subtraction <!--SR:!2028-12-08,954,459-->

<!--/pytextgen-->

For {@{the return type of operators}@}, {@{all of above \(if only `float` and `int` are considered\)}@}, with {@{three exceptions}@}, {@{returns `int` \(integer\)}@} if {@{both operands are `int`, and `float` otherwise}@}. The three exceptions are that {@{`/` \(division\)}@} {@{always return `float`, even if both operands are `int`}@}, {@{applying `**` \(power\) with a negative power}@} results in {@{a `float`}@}, and {@{applying `**` \(power\) on a negative base}@} results in {@{a `complex` \(complex number\) but not an error, which is not discussed here}@}. <!--SR:!2028-01-11,934,342!2029-07-14,1393,362!2028-09-18,1072,342!2028-12-14,960,464!2029-01-17,994,464!2029-01-08,985,464!2028-12-17,963,463!2029-01-07,984,464!2029-01-16,993,464!2028-12-19,965,464!2028-12-23,969,463-->

A note regarding accuracy is that {@{there may be some inaccuracies involved when `float`s are involved}@}, such as {@{`0.1 + 0.2` is `0.30000000000000004` instead of `0.3`}@}. Also, regarding {@{zeros}@}, {@{`0.0` and `-0.0`}@} are {@{technically different `float`s}@}, but they are {@{equivalent for most purposes and even compare the same}@}, i.e. {@{`0.0 == -0.0` is `True`}@}. Finally, {@{a notable error}@} \({@{raising an error}@} causes {@{the program to stop and print out error messages}@}\) is that {@{`/` \(division\), `//` \(floor division\), and `%` \(remainder\)}@} {@{raises `ZeroDivisionError` if the second operand is zero}@}. {@{`**` \(power\)}@} also {@{raises `ZeroDivisionError` if the first operand is zero and the second operand is negative}@}. Finally, {@{`0 ** 0`}@} {@{returns `1` instead of being undefined or raising an error}@}. <!--SR:!2030-03-09,1581,362!2029-01-14,1249,362!2028-03-24,985,342!2029-05-17,1346,362!2027-07-19,803,360!2028-04-29,816,445!2028-04-24,811,445!2028-04-23,810,445!2028-05-04,821,445!2028-04-29,816,445!2028-05-01,818,445!2028-04-28,815,445!2028-04-30,817,445!2028-04-27,814,445!2028-04-01,794,445!2028-04-26,813,445-->

### comparison operators

Below are common comparison operators, all of which returns {@{a boolean}@}. {@{Round brackets \(`()`\)}@} have {@{the highest precedence \(very intuitive\)}@}. The comparison operators below have {@{the same precedence}@}: <!--SR:!fsrs,2032-10-08T08:41:13.443Z,2309,2308.64058775,1,2,10,0,0,2026-06-13T08:41:13.443Z!2028-12-21,967,459!2028-11-17,933,459!2028-12-14,960,459-->

```Python
# pytextgen generate data
from asyncer import create_task_group
from itertools import chain
headers = "operator", "description"
table = (
  ("`in`", "membership test",),
  ("`<`", "lesser than",),
  ("`<=`", "lesser than or equal to",),
  ("`>`", "greater than",),
  ("`>=`", "greater than or equal to",),
  ("`!=`", "not equal to",),
  ("`==`", "equal to",),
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

<!--pytextgen generate section="bd23"--><!-- The following content is generated at 2026-01-25T23:32:21.155962+08:00. Any edits will be overridden! -->

> | operator | description              |
> | -------- | ------------------------ |
> | `in`     | membership test          |
> | `<`      | lesser than              |
> | `<=`     | lesser than or equal to  |
> | `>`      | greater than             |
> | `>=`     | greater than or equal to |
> | `!=`     | not equal to             |
> | `==`     | equal to                 |

<!--/pytextgen-->

<!--pytextgen generate section="d123"--><!-- The following content is generated at 2024-01-30T13:35:46.633801+08:00. Any edits will be overridden! -->

- _(begin)_→::@::←`in` <!--SR:!2033-05-17,2557,409!fsrs,2032-11-03T00:00:00.000Z,2330,2329.96271071,1,2,10,0,0,2026-06-18T00:00:00.000Z-->
- `in`→::@::←`<` <!--SR:!2030-05-19,1658,389!2030-06-22,1674,389-->
- `<`→::@::←`<=` <!--SR:!2030-01-18,1561,389!2028-09-06,1080,369-->
- `<=`→::@::←`>` <!--SR:!2028-02-11,717,369!2029-11-12,1507,389-->
- `>`→::@::←`>=` <!--SR:!2029-06-22,1388,389!fsrs,2032-11-08T00:00:00.000Z,2334,2333.93861993,1,2,10,0,0,2026-06-19T00:00:00.000Z-->
- `>=`→::@::←`!=` <!--SR:!2029-04-23,1339,389!2031-04-18,1856,349-->
- `!=`→::@::←`==` <!--SR:!2029-12-20,1537,389!2033-06-28,2583,409-->
- `==`→::@::←_(end)_ <!--SR:!2028-10-19,1185,389!2030-11-13,1790,389-->

<!--/pytextgen-->

<!--pytextgen generate section="cc23"--><!-- The following content is generated at 2024-01-30T13:35:46.619801+08:00. Any edits will be overridden! -->

- `in`:@:membership test <!--SR:!fsrs,2032-11-08T00:00:00.000Z,2334,2333.93861993,1,2,10,0,0,2026-06-19T00:00:00.000Z-->
- `<`:@:lesser than <!--SR:!2030-11-20,1796,389-->
- `<=`:@:lesser than or equal to <!--SR:!fsrs,2032-10-06T08:41:14.142Z,2307,2307.21123377,1,2,10,0,0,2026-06-13T08:41:14.142Z-->
- `>`:@:greater than <!--SR:!fsrs,2032-11-03T00:00:00.000Z,2330,2329.96271071,1,2,10,0,0,2026-06-18T00:00:00.000Z-->
- `>=`:@:greater than or equal to <!--SR:!fsrs,2032-10-29T00:00:00.000Z,2326,2325.98562,1,2,10,0,0,2026-06-17T00:00:00.000Z-->
- `!=`:@:not equal to <!--SR:!fsrs,2032-11-23T00:00:00.000Z,2346,2345.86098564,1,2,10,0,0,2026-06-22T00:00:00.000Z-->
- `==`:@:equal to <!--SR:!fsrs,2032-11-18T00:00:00.000Z,2342,2341.88784977,1,2,10,0,0,2026-06-21T00:00:00.000Z-->

<!--/pytextgen-->

Do not mix up the equal to operator `==` and {@{the assignment operator `=`}@}. <!--SR:!2033-06-07,2562,409-->

Also, one {@{CAN chain comparison operators}@} in Python, unlike {@{many other languages}@}. For example, {@{`2 <= aNumber <= 5`}@} is equivalent to {@{`2 <= aNumber and aNumber <= 5` except that `aNumber` is evaluated only once}@}. In fact, you can {@{chain any numbers of comparison operators together}@}, even if {@{they do not make sense together as a whole}@}, such as {@{`2 <= aNumber >= 2`}@} being {@{equivalent to `2 <= aNumber and aNumber >= 2` except that `aNumber` is evaluated only once}@}. See <https://docs.python.org/3/reference/expressions.html#comparisons>. <!--SR:!2029-01-15,1259,389!2028-04-13,804,445!2028-04-07,798,445!2028-05-05,822,445!2028-04-22,809,445!2028-05-02,819,445!2028-05-06,823,445!2028-04-25,812,445-->

### logic operators

Below are common logic operators, all of which {@{accept two booleans and return a boolean}@}. {@{Round brackets \(`()`\)}@} have {@{the highest precedence \(very intuitive\)}@}. Operators higher in the list have {@{higher precedence}@}: <!--SR:!2031-04-04,1886,389!2028-11-16,932,459!2028-12-26,972,459!2028-11-27,943,459-->

```Python
# pytextgen generate data
from asyncer import create_task_group
from itertools import chain
headers = "operator", "description"
table = (
  ("`not`", "negate",),
  ("`and`", "and",),
  ("`or`", "or",),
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

<!--pytextgen generate section="2856"--><!-- The following content is generated at 2026-01-25T23:32:21.174500+08:00. Any edits will be overridden! -->

> | operator | description |
> | -------- | ----------- |
> | `not`    | negate      |
> | `and`    | and         |
> | `or`     | or          |

<!--/pytextgen-->

<!--pytextgen generate section="d882"--><!-- The following content is generated at 2024-01-30T13:35:46.722323+08:00. Any edits will be overridden! -->

- _(begin)_→::@::←`not` <!--SR:!fsrs,2032-10-14T14:06:52.732Z,2314,2314.0489373,1,2,10,0,0,2026-06-14T14:06:52.732Z!fsrs,2032-10-29T00:00:00.000Z,2326,2325.98562,1,2,10,0,0,2026-06-17T00:00:00.000Z-->
- `not`→::@::←`and` <!--SR:!fsrs,2032-10-19T03:38:22.286Z,2318,2318.02883016,1,2,10,0,0,2026-06-15T03:38:22.286Z!2033-05-16,2557,409-->
- `and`→::@::←`or` <!--SR:!2028-03-19,1002,369!fsrs,2032-10-24T02:34:59.737Z,2322,2322.00772364,1,2,10,0,0,2026-06-16T02:34:59.737Z-->
- `or`→::@::←_(end)_ <!--SR:!2033-06-12,2567,409!2028-09-14,1159,389-->

<!--/pytextgen-->

<!--pytextgen generate section="ee13"--><!-- The following content is generated at 2024-01-30T13:35:46.696328+08:00. Any edits will be overridden! -->

- `not`:@:negate <!--SR:!2033-01-03,2441,409-->
- `and`:@:and <!--SR:!fsrs,2032-10-09T08:41:15.030Z,2310,2310.06785514,1,2,10,0,0,2026-06-13T08:41:15.030Z-->
- `or`:@:or <!--SR:!2033-07-04,2589,409-->

<!--/pytextgen-->

In particular, {@{`and` has a higher precedence than `or`}@}. This implies {@{`True or False and False` is `True or (False and False)`}@} instead of {@{`(True or False) and False`}@}. The former \(the correct one\) is {@{`True` while the latter \(the wrong one\) is `False`}@}. <!--SR:!2027-12-10,817,439!2027-12-30,829,439!2027-10-17,771,439!fsrs,2029-01-10T00:00:00.000Z,920,920.38812645,1,2,8,0,0,2026-07-05T00:00:00.000Z-->

## mathematics

- `abs(<int/float>)` ::@:: Returns the absolute value of the first argument. The return type is the same as the input type. (Note that the two `float`s, `-0.0` and `0.0`, are technically different, and `abs` turns both of them into `0.0`.) <!--SR:!2027-06-13,774,342!2027-10-19,870,342-->
- `round(<int/float>[, <int/None> = None])` ::@:: Round the first argument to the number of decimal places specified by the 2nd argument (if unspecified, `None`). Tie-breaking rounds to even multiples (for Python 3; Python 2 is round away from zero), so `round(0.5)` is `0`, `round(1.5)` is `2`, and `round(0.75, 1)` and `round(0.85, 1)` are both `0.8`. (Note that `float`s usually cannot represent decimals exactly. For example, `round(2.675, 2)` yields `2.67` instead of the expected `2.68`, because `2.675` is internally represented by a `float` that is not _exactly_ `2.675`.) For the 2nd argument, negative values are possible, and `None` is the same (except for return types) as `0`. The return type is always the same as the input type, except if the first argument is `float` and the 2nd argument is `None` at the same time, then the return type is `int`. <!--SR:!fsrs,2032-01-16T00:00:00.000Z,1999,1998.7482084,1,2,10,0,0,2026-07-27T00:00:00.000Z!2027-01-31,609,322-->
- `math.log(<int/float>)` ::@:: Requires importing `math` first by `import math`. Returns the natural logarithm (base is _e_) of the provided number. Always output a `float`. It does not accept nonpositive (raises a `ValueError` error) or complex numbers (raises a `TypeError` error). The number provided to `sqrt` is always converted into a `float` first before applying the natural algorithm on it. <!--SR:!2031-07-29,1941,363!2027-07-12,803,363-->
- `math.pi` ::@:: A `float` representing the value of pi. It is NOT a function (so `math.pi()` is invalid), but a variable. <!--SR:!2029-08-17,1434,383!2033-03-12,2500,403-->
- `math.sqrt(<int/float>)` ::@:: Requires importing `math` first by `import math`. Returns the square root of the provided number. Always output a `float`. The differences from `<int/float> ** 0.5` are that `sqrt` does not accept negative (raises a `ValueError` error) or complex numbers (raises a `TypeError` error), and the number provided to `sqrt` is always converted into a `float` first before applying the square root on it. <!--SR:!2027-10-25,876,342!2027-04-14,707,322-->
- `random.randint(a, b)` ::@:: Requires importing `random` first by `import random`. Returns a random `int` _N_ such that _a_ ≤ _N_ ≤ _b_. If _a_ > _b_, then raises a `ValueError`. <!--SR:!2027-02-02,684,417!2028-03-19,937,397-->

## string

To define a string in Python, {@{enclose the string in either double quotes `"example"` or single quotes `'example'`. Both are equivalent except that you need to escape double quotes in the strings for the first one and single quotes for the second one}@}. Note that the enclosing quotes are {@{not part of the string}@}. To escape a character, {@{precede the character with a backslash `\`, like `"quo'te \"example\" un'quote"` and `'quo\'te "example" un\'quote'`}@}. Note that you cannot {@{add literal new lines inside a string if you use the above format}@}. Instead, you need to {@{use `\n` to represent newlines}@}. However, you can {@{add literal new lines you enclose the strings in 3 double quotes `"""example"""` or 3 single quotes `'''example'''`}@}. Additionally with this format, {@{you only need to escape quotes if there are 3 consecutive quotes of the same type as the enclosing quotes}@}. <!--SR:!2028-03-09,992,350!2030-06-19,1661,362!2029-01-30,1260,362!2028-12-02,1215,362!2029-04-21,1326,362!2028-01-01,924,342!fsrs,2033-10-28T00:00:00.000Z,2500,2499.77364684,1,2,10,0,0,2026-12-24T00:00:00.000Z-->

`\` is {@{the escape character}@}. Apart from {@{escaping quotes (`\"`, `\'`) and itself (`\\`)}@}, it can also {@{represent a newline using `\n` and a tab character (kinda like a wider space, but not exactly) using `\t`}@}. <!--SR:!2030-11-19,1773,383!2030-03-26,1603,383!2029-06-23,1389,383-->

To {@{find the length of a string}@}, use {@{`len(str)`, which returns an `int` representing the number of characters in `str`}@}. To {@{concatenate/join two strings}@}, use {@{the `+` operator}@}. If {@{the `+` operator is applied between a `str` and another (incompatible) type}@}, then {@{a `TypeError` will be raised}@}. <!--SR:!2033-06-11,2566,409!2030-04-06,1613,389!fsrs,2032-11-13T00:00:00.000Z,2338,2337.91372861,1,2,10,0,0,2026-06-20T00:00:00.000Z!fsrs,2032-10-24T02:34:58.926Z,2322,2322.00772364,1,2,10,0,0,2026-06-16T02:34:58.926Z!fsrs,2033-06-24T00:00:00.000Z,2508,2507.95284672,1,2,10,0,0,2026-08-12T00:00:00.000Z!2033-10-12,2689,426-->

Like lists, strings can be {@{indexed using the `string_var[n]`, which access the _n_+1-th character of the string \(i.e. `string_var[0]` is the 1st character\)}@}. If {@{the index is out of range}@}, then {@{an `IndexError` will be raised}@}. But unlike lists, strings {@{cannot be modified using the indexing notation, because strings in Python are immutable (not modifiable)}@}. <!--SR:!fsrs,2032-10-23T00:00:00.000Z,2278,2278.18510575,1,2,10,0,0,2026-07-29T00:00:00.000Z!2027-02-06,687,417!2027-01-20,672,417!2027-01-14,667,417-->

## output

In {@{a Jupyter notebook}@}, it outputs {@{the value of the last expression (and prints nothing if the last expression is `None`)}@}. Note that {@{assignments are not expressions, and do not produce output as the last expression}@}. To get it to print more things, {@{use `print(<any>...)`}@}. It can {@{print anything (and prints `None` if the last expression is `None`)}@}. Note that it automatically {@{adds a newline after the printed content}@}, so each `print` {@{outputs on a new line instead of being glued together in a single line}@}. Also, when multiple arguments are passed, {@{each argument is joined into a single string, separated by a space in between}@}. When {@{no arguments are passed, only a newline is printed}@}. <!--SR:!2030-02-20,1577,383!2032-11-19,2396,403!2030-10-25,1748,383!2032-10-24,2394,403!2030-01-13,1553,383!2028-03-31,962,363!2029-02-23,1296,383!2033-06-13,2568,403!2028-05-03,820,445-->

Note that strings are outputted, escaped {@{with `\` properly (without unnecessary escapes)}@}, and preferably {@{wrapped in `'`, and only uses `"` if there is at least 1 `'` in the string but not any `"`}@}. <!--SR:!fsrs,2032-12-09T00:00:00.000Z,2358,2357.77450357,1,2,10,0,0,2026-06-26T00:00:00.000Z!2033-08-12,2628,414-->

If {@{you do not want a newline to be printed automatically afterwards}@}, `print` has {@{the `end` argument, which is used like `print(..., end=...)`}@}. The value passed to it {@{must be either a `str` or `None`, and `None` is the default value if you do not specify `end` and represents a newline, explaining why a newline is automatically printed without using `end`}@}. If `end` is used, then after {@{printing the passed objects as strings}@}, {@{the string passed to `end`}@} is also {@{printed (or if `end` is `None`, a newline is printed)}@}. For example, {@{`print(..., end="")`}@} {@{disables automatically printing a newline afterwards}@}, while {@{`print(..., end=" ")`}@} {@{automatically prints a space instead of a newline afterwards}@}. <!--SR:!2027-10-14,890,412!fsrs,2034-01-17T00:00:00.000Z,2649,2649.05046224,1,2,10,0,0,2026-10-17T00:00:00.000Z!2027-10-08,884,412!2028-08-07,1000,352!fsrs,2034-01-01T00:00:00.000Z,2637,2637.33384176,1,2,10,0,0,2026-10-13T00:00:00.000Z!2029-03-31,1033,470!2029-03-20,1022,470!2029-04-10,1043,470!2029-03-19,1021,470!2029-03-17,1019,470-->

## variable

To {@{assign a value or the result of an expression to a variable}@}, use {@{`=`}@}: <!--SR:!2028-03-10,987,342!2030-01-14,1539,362-->

```Python
variableName = 1 + 2
```

One does not need to {@{declare the variable and its type}@} before {@{assigning to it}@}. Reassigning the variable (i.e. {@{replacing the variable value}@}) uses {@{the same syntax as above}@}. To {@{use the value of a variable}@}, {@{simply write the variable name}@}. <!--SR:!2029-08-08,1412,362!2030-01-27,1548,362!2027-09-13,834,342!2028-01-02,925,342!2030-03-07,1578,362!fsrs,2027-01-31T00:00:00.000Z,142,142.42562933,1,2,2,0,0,2026-09-11T00:00:00.000Z-->

Variable names are {@{case sensitive, cannot be keywords}@}, cannot have {@{some characters like spaces \(but underscores `_` are okay\), and cannot begin with some characters like numbers}@}. Also, while allowed, it is recommended to {@{not use builtin names, e.g. `print`}@}, as we will {@{no longer be able to use those builtin functions of variables later \(replaced by us\)}@}. <!--SR:!fsrs,2033-06-15T00:00:00.000Z,2403,2402.51677386,1,2,10,0,0,2026-11-16T00:00:00.000Z!2028-07-18,1097,350!2028-12-03,949,459!2028-11-18,934,459-->

Variable name should be {@{descriptive of the values it is supposed to hold}@}. <!--SR:!2029-09-23,1449,362-->

ISOM 2020 note: {@{`+=`, `-=`, `*=`, `/=`, etc.}@} are not {@{taught and should NOT be used in exercises or exams}@}. <!--SR:!2027-02-08,688,417!2027-02-04,685,417-->

## data types

Below are common data types:

- `NoneType` :@: The type for the `None` value. <!--SR:!2030-05-02,1624,362-->
- `bool` :@: A boolean, which is either `True` or `False`. Note that `bool`s are also `int`s. In particular, `True == 1` and `False == 0`, and can be used in arithmetic operators. <!--SR:!2029-01-25,1255,362-->
- `float` :@: A floating point number with double precision (15 to 17 significant figures). One can effectively treat it as a decimal number for most purposes. `float` can hold integers as well, with only the internal representation being different from `int`. Example: `1.`, `3.14`, `9.20`, `2e3` (2×10<sup>3</sup>). <!--SR:!2027-05-03,726,330-->
- `int` :@: An integer. Example: `42`. <!--SR:!2029-08-09,1413,362-->
- `str` :@: A piece of text. Example: `"Hello"`. <!--SR:!2029-02-27,1284,362-->

Some interesting facts about `float`s:  `print`, for relatively small `float`s, {@{it always outputs at least 1 decimal place for `float`s, and outputs at most as many digits as needed to represent the number exactly}@}. For relatively large `floats`, {@{it outputs the float in exponential notation, e.g. `1e+100`, `1.2e-100`, etc.}@} `1` is {@{an `int` while `1.` and `1.0` are `float`s representing the same value `1`}@}. <!--SR:!2027-11-15,893,342!2027-01-23,661,330!2029-04-28,1344,383-->

To get the type of a value, {@{use `type(<any>)`, which will return the type of `<any>`}@}. Note that the return type is {@{a special type called classes, which we will not go into detail here}@}. On Jupyter, {@{without using `print` (i.e. placing `type(<any>)` as the last expression), it will simply print out the type name, e.g. `float`, `int`, etc.}@} In most other situations, including {@{evaluating `type(<any>)` in your local Python installation instead of Jupyter}@}, it will {@{print out `<class '<type>'>`, with `<type>` replaced by the type name, e.g. `<class 'float'>`, `<class 'int'>`, etc.}@} <!--SR:!2029-03-26,1305,362!2030-01-04,1529,362!2028-05-18,1040,342!2027-09-10,831,342!2029-02-06,1256,350-->

### data type conversion

We can convert a value (`value`) into other data types using {@{`float(value)`, `int(value)`, and `str(value)`}@}. If {@{the data type of `value` and the resulting data type are the same}@}, {@{the same value is simply returned}@}. Note that not all {@{conversions are valid, and will throw a `ValueError` if it is invalid}@}. <!--SR:!2032-11-05,2382,400!2033-03-10,2498,400!2029-11-09,1497,380!2029-08-07,1423,380-->

- `bool(value)` ::@:: Converts `value` to a `bool`. If it is an `int` or `float`, converts to `True` unless `value` is zero, i.e. `value == 0`. If it is a `str` or `list`, converts to `True` unless `value` is empty, i.e. `value == ""` or `value == []`. There are also many other situations where `value` returns `True` unless `value` satisfies something, which will be unmentioned here. It is very difficult to get a `TypeError` or `ValueError` from this conversion, but possible with some very special types that will not be mentioned here. For exams, please use more explicit operations instead of this conversion, e.g. `len(list) == 0` instead of `not list`. <!--SR:!2029-06-27,1365,386!2030-08-18,1737,406-->
- `float(value)` ::@:: Converts `value` to a `float`. If it is an `int`, the same value but in `float` is returned. If it is a `str`, it removes whitespaces (spaces) surrounding the string and then parse it as a `float`, and raises a `ValueError` if it is invalid, e.g. an empty string, the string `.` (but not `0.`, `.0`, etc.), contains alphabets (except for `e` as used in exponential notation, e.g. `1e+100` and `1.2e-100` are valid), etc. (But `float("1.")`, `float(".1")`, `float("  4.2  ")`, etc. are valid. In general, if the string is a valid `float` when treated as Python code, the string is valid.) <!--SR:!2028-03-04,987,360!2030-11-21,1733,340-->
- `int(value)` ::@:: Converts `value` to a `int`. If it is an `float`, the numbers behind the decimal point `.` is removed and then the rest is returned as an `int`. If it is a `str`, it removes whitespaces (spaces) surrounding the string and then parse it as a `int`, and raises a `ValueError` if it is invalid, e.g. an empty string, contains a decimal point `.`, contains alphabets, etc. (But `int("  4  ")` is valid. In general, if the string is a valid `int` when treated as Python code, the string is valid.) <!--SR:!2027-10-06,857,360!2029-08-06,1422,380-->
- `list(value)` ::@:: Converts `value` to a `list`. If it is a `str`, then the resulting list consists of its individual characters (but note each individual character is still a `str`). If it is a `range(n)`, then the resulting list consists of `int`s from `0` (inclusive) to `n - 1` (inclusive). There are some other valid conversions not mentioned here. If the conversion is invalid (e.g. `value` is `int`), then it raises a `TypeError`. <br/> additional information: Technically speaking, if `value` is _iterable_, then the resulting list consists of elements of that iterable. Otherwise, it raises a `TypeError`. <!--SR:!2030-03-23,1617,406!2028-07-22,1105,386-->
- `str(value)` ::@:: Converts `value` to a `str`. (Almost) anything can be converted into a `str`. The resulting string is the same as that outputted by `print(value)`. <!--SR:!2028-04-28,1020,360!2032-04-14,2233,400-->

## input

We can {@{request user input using `input(prompt)`}@}, where `prompt` is {@{an (optional) value (not necessarily a `str`) to be printed}@} \(like {@{`print(...)`}@}, but {@{without automatically printing a newline and only accepts a single argument}@}\) before {@{asking for input}@}. Note that {@{some Juypter notebooks}@} {@{automatically adds a space after printing the string}@}, while {@{other environments do not}@}. {@{The user input ends}@} when user enters {@{a newline to confirm the input, i.e. presses enter}@}. Then, it will {@{return a string, keeping any leading or trailing spaces}@}, but not {@{the newline the user typed at the end to confirm the input}@}. <!--SR:!2032-07-16,2236,360!2029-09-11,1451,380!2029-11-03,1487,380!2029-01-25,1181,360!2029-01-12,977,466!2029-02-07,998,466!2028-12-29,963,466!2029-02-13,1003,466!2028-12-22,956,466!2028-12-28,962,466!2029-02-06,997,466!2029-01-17,981,466-->
