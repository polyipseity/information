---
aliases:
  - VBA basic
  - VBA basics
tags:
  - flashcard/active/special/academia/HKUST/COMP_1029V/basics
  - language/in/English
---

# VBA basics

```Python
# pytextgen generate module
# import ../../../../scripts/utility.py.md
```

## variable

Before using a variable, it needs to be {@{declared using the keyword `Dim` first}@}. The syntax is {@{`Dim VariableName As Type`}@}. You can also declare multiple variables in one line, like {@{`Dim VariableName1 As Type1, VariableName2 As Type2`}@}. <!--SR:!2027-07-05,895,330!2027-01-18,820,330!fsrs,2033-06-16T00:00:00.000Z,2551,2550.5339088,1,2,10,0,0,2026-06-22T00:00:00.000Z-->

To assign variables, use {@{the equals operator `=`, like `Variable = Value`}@}. For object types (basically anything that are not simple types like numbers, strings, booleans), you need to {@{prepend `Set` before the variable as well, like `Set ObjectVariable = Value`}@}. <!--SR:!2028-11-02,1349,350!2031-08-06,2040,330-->

## types

Below are common data types:

```Python
# pytextgen generate data
from asyncer import create_task_group
from itertools import chain
headers = "type", "description"
table = (
  ("`Boolean`", "Either `True` or `False`."),
  ("`Double`", "A floating point number with double precision (15 to 17 significant figures). One can effectively treat it as a decimal number for most purposes.",),
  ("`Integer`", "An integer from -2<sup>15</sup> = -32768 to 2<sup>15</sup>-1 = 32767.",),
  ("`Long`", "An integer from -2<sup>31</sup> = -2147483648 to 2<sup>31</sup>-1 = 2147483647.",),
  ("`Single`", "A floating point number with single precision (6 to 9 significant figures). One can effectively treat it as a decimal number for most purposes.",),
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

<!--pytextgen generate section="2f02"--><!-- The following content is generated at 2026-01-25T23:32:20.906895+08:00. Any edits will be overridden! -->

> | type      | description                                                                                                                                       |
> | --------- | ------------------------------------------------------------------------------------------------------------------------------------------------- |
> | `Boolean` | Either `True` or `False`.                                                                                                                         |
> | `Double`  | A floating point number with double precision (15 to 17 significant figures). One can effectively treat it as a decimal number for most purposes. |
> | `Integer` | An integer from -2<sup>15</sup> = -32768 to 2<sup>15</sup>-1 = 32767.                                                                             |
> | `Long`    | An integer from -2<sup>31</sup> = -2147483648 to 2<sup>31</sup>-1 = 2147483647.                                                                   |
> | `Single`  | A floating point number with single precision (6 to 9 significant figures). One can effectively treat it as a decimal number for most purposes.   |

<!--/pytextgen-->

<!--pytextgen generate section="652a"--><!-- The following content is generated at 2024-03-07T00:04:17.291438+08:00. Any edits will be overridden! -->

- _(begin)_→::@::←`Boolean` <!--SR:!2029-08-12,1587,365!2028-02-28,1156,350-->
- `Boolean`→::@::←`Double` <!--SR:!2028-06-12,1238,350!2027-04-15,632,330-->
- `Double`→::@::←`Integer` <!--SR:!2033-06-04,2582,350!2027-03-14,856,330-->
- `Integer`→::@::←`Long` <!--SR:!2029-07-19,1447,310!2027-11-05,1045,345-->
- `Long`→::@::←`Single` <!--SR:!2029-03-16,1321,325!2027-11-02,1043,345-->
- `Single`→::@::←_(end)_ <!--SR:!2028-02-23,1152,350!2028-11-19,1363,350-->

<!--/pytextgen-->

<!--pytextgen generate section="3b1a"--><!-- The following content is generated at 2024-03-07T00:04:17.302448+08:00. Any edits will be overridden! -->

- `Boolean`:@:Either `True` or `False`. <!--SR:!2028-05-31,1230,350-->
- `Double`:@:A floating point number with double precision (15 to 17 significant figures). One can effectively treat it as a decimal number for most purposes. <!--SR:!fsrs,2035-04-27T00:00:00.000Z,3046,3045.6781356,1,2,11,0,0,2026-12-24T00:00:00.000Z-->
- `Integer`:@:An integer from -2<sup>15</sup> = -32768 to 2<sup>15</sup>-1 = 32767. <!--SR:!2029-06-28,1553,365-->
- `Long`:@:An integer from -2<sup>31</sup> = -2147483648 to 2<sup>31</sup>-1 = 2147483647. <!--SR:!fsrs,2034-12-12T00:00:00.000Z,2941,2940.97070555,1,2,11,0,0,2026-11-23T00:00:00.000Z-->
- `Single`:@:A floating point number with single precision (6 to 9 significant figures). One can effectively treat it as a decimal number for most purposes. <!--SR:!fsrs,2033-10-22T00:00:00.000Z,2533,2533.39056018,1,2,10,0,0,2026-11-15T00:00:00.000Z-->

<!--/pytextgen-->

One cannot usually assign a value of a type to a variable {@{declared with a different type}@}: <!--SR:!2027-02-17,835,330-->

```VB
Dim ADouble As Double, AnObject As Object
Set AnObject = 3.14 ' runtime error
ADouble = Range("A1") ' runtime error
ADouble = 3.14 ' okay
```

In some circumstances, the value can be {@{implicitly converted to the type of the variable, though sometimes with loss of data}@}: <!--SR:!2027-12-17,1077,345-->

```VB
Dim ALong as Long
ALong = 2.5 ' `ALong` is rounded to 2 as VBA uses banker's rounding
```

## output

To output things, we can use {@{a message box by calling `MsgBox message[, icon][, title]`}@}. `message` refers to {@{the message}@}, `icon`, by default {@{no icon, refers to icon shown next to the message}@}, and `title`, by default {@{`Microsoft Excel`, is the title}@}. If you want to {@{specify a optional argument}@} that is after {@{another optional argument that you do not want to specify}@}, {@{leave the argument blank}@}, like {@{`MsgBox "message", , "title"`}@}. <!--SR:!2027-02-28,786,325!2028-07-11,800,305!2027-06-16,881,330!2027-05-27,484,400!2027-07-30,536,400!2027-05-26,483,400!2027-07-31,537,400!2027-07-29,535,400-->

There are several icons. Some of them are {@{`vbCritical`, `vbExclamation`, `vbInformation`, and `vbQuestion`}@}. <!--SR:!2029-08-19,1415,285-->

## input

To accept user input, we can use {@{an input box by calling `Input = InputBox(prompt[, title][, default])`}@}. `prompt` refers to {@{the message, `title`, by default `Microsoft Excel`, is the title, and `default`, by default empty, is the initial value in the input box. The user input is assigned to the variable `Input`}@}. Similar to [output](#output), you can skip optional arguments by {@{leaving it blank}@}. <!--SR:!2027-04-25,854,310!2028-01-13,1099,345!2027-06-25,962,350-->

## parentheses

When calling {@{subroutines or functions}@}, sometimes we {@{use parentheses `()`, sometimes we do not}@}. We {@{only use parentheses}@} when we need to {@{use the output of the called function, otherwise we do not}@}. As {@{subroutines have no output}@}, calling {@{them never needs parentheses}@}. {@{The only exception}@} is when you need to use {@{the output of a function providing no arguments (so includes having optional arguments only)}@}, then {@{having parentheses or not are both okay}@}. <!--SR:!fsrs,2031-09-18T00:00:00.000Z,1823,1822.9335147,2.49272837,2,10,0,0,2026-09-21T00:00:00.000Z!fsrs,2033-07-04T00:00:00.000Z,2564,2564.24305872,1,2,10,0,0,2026-06-27T00:00:00.000Z!2031-08-24,2058,330!2030-01-24,1467,305!fsrs,2028-03-22T11:08:18.217Z,648,647.95923499,1,2,8,0,0,2026-06-13T11:08:18.217Z!fsrs,2028-03-27T11:08:17.518Z,653,652.69585508,1,2,8,0,0,2026-06-13T11:08:17.518Z!fsrs,2028-05-09T00:00:00.000Z,688,687.7179261,1,2,8,0,0,2026-06-21T00:00:00.000Z!fsrs,2028-06-03T00:00:00.000Z,707,706.72935933,1,2,8,0,0,2026-06-27T00:00:00.000Z!fsrs,2028-06-08T00:00:00.000Z,711,711.47002587,1,2,8,0,0,2026-06-28T00:00:00.000Z-->
