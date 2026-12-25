---
aliases:
  - Python control flow
  - Python control flows
tags:
  - flashcard/active/special/academia/HKUST/BIEN_3300/Python/control_flow
  - language/in/English
---

# Python control flow

Keep in mind a thing mostly unique to Python: {@{Indentation matters in Python, so do not omit the indentations shown below.}@} <!--SR:!fsrs,2029-06-21T00:00:00.000Z,1045,1045.2595081,1,2,9,0,0,2026-08-11T00:00:00.000Z-->

## branching

An `if` statement consists of {@{a condition and a statement block}@}: <!--SR:!fsrs,2029-11-08T00:00:00.000Z,1138,1137.78464757,1,2,9,0,0,2026-09-27T00:00:00.000Z-->

```Python
if condition:
  statement_block
```

The semantics of `if` is obvious: If {@{the condition is `true`, then the following statement is executed}@}. Otherwise, {@{it is not executed}@}. Note that the condition itself is {@{always executed}@}. <!--SR:!2028-01-22,634,330!fsrs,2031-02-19T00:00:00.000Z,1526,1525.65139621,1,2,9,0,0,2026-12-16T00:00:00.000Z!fsrs,2031-03-26T00:00:00.000Z,1553,1552.626781,1,2,9,0,0,2026-12-24T00:00:00.000Z-->

An `if...else` statement consists of {@{a condition and two statement blocks}@}: <!--SR:!fsrs,2029-08-14T00:00:00.000Z,1088,1087.80493378,1,2,9,0,0,2026-08-22T00:00:00.000Z-->

```Python
if condition:
  statement_block
else:
  statement_block
```

The semantics of `if...else` is also obvious: If {@{the condition is `true`, then the first statement block is executed}@}. Otherwise, {@{the second statement block is executed}@}. Note that the condition itself is {@{always executed}@}. <!--SR:!fsrs,2029-07-05T00:00:00.000Z,1057,1056.88673602,1,2,9,0,0,2026-08-13T00:00:00.000Z!fsrs,2031-03-24T00:00:00.000Z,1551,1551.20170878,1,2,9,0,0,2026-12-24T00:00:00.000Z!fsrs,2031-02-04T00:00:00.000Z,1514,1513.91512007,1,2,9,0,0,2026-12-13T00:00:00.000Z-->

In Python, one usually does not chain `if...else`. Instead, Python provides {@{the keyword `elif`}@} so that {@{`if...elif...else` represents the chained `if...else if...else` in most programming languages}@}: <!--SR:!fsrs,2029-11-17T00:00:00.000Z,1145,1145.44606232,1,2,9,0,0,2026-09-29T00:00:00.000Z!fsrs,2031-03-27T00:00:00.000Z,1554,1554.04905726,1,2,9,0,0,2026-12-24T00:00:00.000Z-->

```Python
if condition1:
  ...
elif condition2:
  ...
else:
  ...
```

{@{The semantics of `if...elif...else`}@} can be found by {@{considering the semantics of chaining `if...else`}@}: {@{The statement block after the first `true` condition}@} is {@{executed}@}. If there are {@{no `true` conditions}@}, {@{the statement block after `else` is executed}@} if {@{there is an `else`}@}. Otherwise, {@{nothing is executed}@}. Note that {@{the conditions up until the first `true` condition \(inclusive\)}@} are themselves {@{always executed in the appearance order}@}, ignoring {@{statement blocks along the way}@}. If {@{there are no `true` conditions}@}, {@{all conditions}@} are always {@{executed in the appearance order}@}, followed by {@{the `else` statement block if there is one}@}. <!--SR:!fsrs,2029-12-04T00:00:00.000Z,1159,1159.34014939,1,2,9,0,0,2026-10-02T00:00:00.000Z!fsrs,2030-01-08T00:00:00.000Z,1187,1187.45608877,1,2,9,0,0,2026-10-09T00:00:00.000Z!fsrs,2029-09-24T00:00:00.000Z,1119,1118.59914239,1,2,9,0,0,2026-09-01T00:00:00.000Z!fsrs,2029-09-19T00:00:00.000Z,1115,1114.75652523,1,2,9,0,0,2026-08-31T00:00:00.000Z!fsrs,2030-01-04T00:00:00.000Z,1184,1183.64577796,1,2,9,0,0,2026-10-08T00:00:00.000Z!fsrs,2030-04-05T00:00:00.000Z,1256,1255.75476993,1,2,9,0,0,2026-10-27T00:00:00.000Z!fsrs,2030-02-06T00:00:00.000Z,1210,1210.28222352,1,2,9,0,0,2026-10-15T00:00:00.000Z!fsrs,2030-04-27T00:00:00.000Z,1273,1273.23377775,1,2,9,0,0,2026-11-01T00:00:00.000Z!fsrs,2029-09-24T00:00:00.000Z,1119,1118.59914239,1,2,9,0,0,2026-09-01T00:00:00.000Z!fsrs,2029-07-26T00:00:00.000Z,1072,1072.36160804,1,2,9,0,0,2026-08-19T00:00:00.000Z!fsrs,2030-04-14T00:00:00.000Z,1263,1263.3108468,1,2,9,0,0,2026-10-29T00:00:00.000Z!fsrs,2030-02-21T00:00:00.000Z,1222,1221.67255456,1,2,9,0,0,2026-10-18T00:00:00.000Z!fsrs,2030-03-17T00:00:00.000Z,1241,1240.62340626,1,2,9,0,0,2026-10-23T00:00:00.000Z!fsrs,2030-01-18T00:00:00.000Z,1195,1195.07164214,1,2,9,0,0,2026-10-11T00:00:00.000Z!fsrs,2030-03-02T00:00:00.000Z,1229,1229.25786194,1,2,9,0,0,2026-10-20T00:00:00.000Z-->

If there are {@{no statements to be executed in a branch}@}, you {@{must still put a properly indented `pass` statement}@}, which {@{does nothing, for that branch}@}. This is also {@{true for other control flow constructs introduced below}@}. For example: <!--SR:!fsrs,2030-04-10T00:00:00.000Z,1260,1259.53358194,1,2,9,0,0,2026-10-28T00:00:00.000Z!fsrs,2030-03-31T00:00:00.000Z,1252,1251.97430334,1,2,9,0,0,2026-10-26T00:00:00.000Z!fsrs,2029-06-25T00:00:00.000Z,1049,1049.13725568,1,2,9,0,0,2026-08-11T00:00:00.000Z!2027-07-09,443,390-->

```Python
if condition:
  pass # required, otherwise error
```

Python has {@{no `switch` statements}@}. Since {@{Python 3.10}@}, Python has {@{a similar construct called `match...case` statement}@}, but it will {@{not be described here}@}. <!--SR:!fsrs,2030-02-16T00:00:00.000Z,1218,1217.87747351,1,2,9,0,0,2026-10-17T00:00:00.000Z!fsrs,2029-09-03T00:00:00.000Z,1103,1103.2172026,1,2,9,0,0,2026-08-27T00:00:00.000Z!fsrs,2030-04-29T00:00:00.000Z,1275,1274.63302429,1,2,9,0,0,2026-11-01T00:00:00.000Z!fsrs,2029-12-11T00:00:00.000Z,1165,1164.5679841,1,2,9,0,0,2026-10-03T00:00:00.000Z-->

## iteration

In Python, iteration is done through using `for...in`. A `for...in` statement consists of {@{loop variables, iterable, and a statement block}@}: <!--SR:!fsrs,2030-02-25T00:00:00.000Z,1225,1225.46601476,1,2,9,0,0,2026-10-19T00:00:00.000Z-->

```Python
for loop_variables in iterable:
  statement_block
```

Iterables can be {@{ranges, strings, lists, and many more not mentioned here}@}. The semantics of `for...in` is that for {@{each element in the iterable}@}, {@{the loop variables are assigned that element}@} and then {@{the statement block is executed}@}. <!--SR:!fsrs,2029-12-25T00:00:00.000Z,1176,1176.0199518,1,2,9,0,0,2026-10-06T00:00:00.000Z!fsrs,2029-06-09T00:00:00.000Z,1037,1037.49777357,1,2,9,0,0,2026-08-07T00:00:00.000Z!fsrs,2031-02-28T00:00:00.000Z,1533,1533.46834564,1,2,9,0,0,2026-12-18T00:00:00.000Z!fsrs,2031-02-09T00:00:00.000Z,1518,1517.82869046,1,2,9,0,0,2026-12-14T00:00:00.000Z-->

To emulate the traditional `for` loop, one uses {@{`range` and specifies the starting point (inclusive), ending point (exclusive), and step}@}. A `for` loop with code in the form of `for (int idx = begin; idx < end; idx += step)` translates to {@{`for idx in range(begin, end, step):` (if `step` is negative, then `idx < end` becomes `idx > end`)}@}. `range(begin, end, step)` has shorter forms: {@{`range(begin, end)` is equivalent to `range(begin, end, 1)` and `range(end)` is equivalent to `range(0, end, 1)`}@}. <!--SR:!fsrs,2029-06-26T00:00:00.000Z,1049,1049.13725568,1,2,9,0,0,2026-08-12T00:00:00.000Z!fsrs,2029-11-03T00:00:00.000Z,1134,1133.95119242,1,2,9,0,0,2026-09-26T00:00:00.000Z!fsrs,2029-07-04T00:00:00.000Z,1057,1056.88673602,1,2,9,0,0,2026-08-12T00:00:00.000Z-->

In Python, `while` can also perform iteration. A `while` statement consists of {@{a condition and a statement block}@}: <!--SR:!fsrs,2030-01-13T00:00:00.000Z,1191,1191.26470738,1,2,9,0,0,2026-10-10T00:00:00.000Z-->

```Python
while condition:
  statement_block
```

The semantics of `while` is that {@{the condition is executed first}@}. If {@{the condition is `true`}@}, the statement block is {@{executed and then we repeat the above process again}@}. If {@{the condition is `false`}@}, {@{the `while` statement ends its execution}@}. <!--SR:!fsrs,2030-01-28T00:00:00.000Z,1203,1202.68030072,1,2,9,0,0,2026-10-13T00:00:00.000Z!fsrs,2031-02-14T00:00:00.000Z,1522,1521.74078084,1,2,9,0,0,2026-12-15T00:00:00.000Z!fsrs,2029-08-25T00:00:00.000Z,980,980.24800585,1.85586587,2,9,0,0,2026-12-19T00:00:00.000Z!fsrs,2031-02-24T00:00:00.000Z,1530,1529.56054156,1,2,9,0,0,2026-12-17T00:00:00.000Z!fsrs,2031-02-24T00:00:00.000Z,1530,1529.56054156,1,2,9,0,0,2026-12-17T00:00:00.000Z-->

If there are {@{no statements to be executed in an iteration}@}, you {@{must still put a properly indented `pass` statement}@}, which {@{does nothing, for that iteration}@}. For example: <!--SR:!fsrs,2030-03-07T00:00:00.000Z,1233,1233.04800529,1,2,9,0,0,2026-10-21T00:00:00.000Z!fsrs,2030-02-01T00:00:00.000Z,1206,1206.48213635,1,2,9,0,0,2026-10-14T00:00:00.000Z!2027-06-12,433,390-->

```Python
for loop_variables in iterable:
  pass # required, otherwise error
```

```Python
while condition:
  pass # required, otherwise error
```

You can of course {@{put branches and loops}@} inside loops. <!--SR:!fsrs,2029-06-29T00:00:00.000Z,1053,1053.01305103,1,2,9,0,0,2026-08-11T00:00:00.000Z-->
