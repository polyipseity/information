---
aliases:
  - equivalent infinitesimal
  - equivalent infinitesimals
  - indeterminate form
  - indeterminate forms
tags:
  - flashcard/active/general/eng/L_Hôpital_s_rule
  - language/in/English
---

# indeterminate form

```Python
# pytextgen generate module
# import ../../scripts/utility.py.md
```

## evaluating indeterminate forms

### equivalent infinitesimal

#### x→0

```Python
# pytextgen generate data
from itertools import chain
return await memorize_map(
  __env__.cwf_sects("499f", "39dd", "f234",),
  {
    R"$\sin{x}$": R"$x$",
    R"$\arcsin{x}$": R"$x$",
    R"$\sinh{x}$": R"$x$",
    R"$\tan{x}$": R"$x$",
    R"$\arctan{x}$": R"$x$",
    R"$\ln(1+x)$": R"$x$",
    R"$1-\cos{x}$": R"$\frac{x^2}2$",
    R"$\cosh{x}-1$": R"$\frac{x^2}2$",
    R"$a^x-1$": R"$x\ln{a}$",
    R"$e^x-1$": R"$x$",
    R"$(1+x)^a-1$": R"$ax$",
  },
  delimiter=R" $\sim$ ",
)
```

<!--pytextgen generate section="499f"--><!-- The following content is generated at 2023-11-21T12:44:22.983521+08:00. Any edits will be overridden! -->

> 1. $\sin{x}$ $\sim$ $x$
> 2. $\arcsin{x}$ $\sim$ $x$
> 3. $\sinh{x}$ $\sim$ $x$
> 4. $\tan{x}$ $\sim$ $x$
> 5. $\arctan{x}$ $\sim$ $x$
> 6. $\ln(1+x)$ $\sim$ $x$
> 7. $1-\cos{x}$ $\sim$ $\frac{x^2}2$
> 8. $\cosh{x}-1$ $\sim$ $\frac{x^2}2$
> 9. $a^x-1$ $\sim$ $x\ln{a}$
> 10. $e^x-1$ $\sim$ $x$
> 11. $(1+x)^a-1$ $\sim$ $ax$

<!--/pytextgen-->

<!--pytextgen generate section="39dd"--><!-- The following content is generated at 2024-01-04T20:17:52.099769+08:00. Any edits will be overridden! -->

- $\sin{x}$:@:$x$ <!--SR:!2028-06-17,1291,350-->
- $\arcsin{x}$:@:$x$ <!--SR:!2028-03-21,1225,350-->
- $\sinh{x}$:@:$x$ <!--SR:!2028-02-26,1206,350-->
- $\tan{x}$:@:$x$ <!--SR:!2027-06-22,1011,350-->
- $\arctan{x}$:@:$x$ <!--SR:!2028-11-25,1419,350-->
- $\ln(1+x)$:@:$x$ <!--SR:!2028-02-29,1208,350-->
- $1-\cos{x}$:@:$\frac{x^2}2$ <!--SR:!fsrs,2034-07-26T00:00:00.000Z,2901,2900.56918297,1,2,11,0,0,2026-08-16T00:00:00.000Z-->
- $\cosh{x}-1$:@:$\frac{x^2}2$ <!--SR:!2032-04-04,2282,330-->
- $a^x-1$:@:$x\ln{a}$ <!--SR:!fsrs,2035-07-14T00:00:00.000Z,3145,3145.22938836,1,2,11,0,0,2026-12-03T00:00:00.000Z-->
- $e^x-1$:@:$x$ <!--SR:!2027-10-11,1096,350-->
- $(1+x)^a-1$:@:$ax$ <!--SR:!fsrs,2031-07-18T00:00:00.000Z,1821,1820.85981252,3.98153807,2,10,0,0,2026-07-23T00:00:00.000Z-->

<!--/pytextgen-->

<!--pytextgen generate section="f234"--><!-- The following content is generated at 2024-01-04T20:17:52.183338+08:00. Any edits will be overridden! -->

- $x$:@:$\sin{x}$, $\arcsin{x}$, $\sinh{x}$, $\tan{x}$, $\arctan{x}$, $\ln(1+x)$, $e^x-1$ <!--SR:!2027-04-25,612,210-->
- $\frac{x^2}2$:@:$1-\cos{x}$, $\cosh{x}-1$ <!--SR:!2027-01-29,527,270-->
- $x\ln{a}$:@:$a^x-1$ <!--SR:!fsrs,2028-02-09T00:00:00.000Z,534,533.91073566,4.98215312,2,8,0,0,2026-08-24T00:00:00.000Z-->
- $ax$:@:$(1+x)^a-1$ <!--SR:!2032-12-16,2394,310-->

<!--/pytextgen-->

#### x→∞

To {@{derive the equivalent infinitesimals}@} when {@{$x \to \pm\infty$}@}, {@{replace all $x$ with $\frac 1 x$}@} in {@{the [equivalent infinitesimals when $x \to 0^\pm$](#x→0)}@} \({@{$x \to +\infty$}@} becomes {@{$x \to 0^+$}@}, {@{$x \to -\infty$ becomes $x \to 0^-$}@}\). <!--SR:!2029-08-13,1460,364!2027-01-12,409,373!fsrs,2032-02-01T00:00:00.000Z,1865,1865.34873084,1,2,10,0,0,2026-12-24T00:00:00.000Z!2027-01-20,416,373!fsrs,2032-02-03T00:00:00.000Z,1867,1866.79982669,1,2,10,0,0,2026-12-24T00:00:00.000Z!fsrs,2032-02-01T00:00:00.000Z,1865,1865.34873084,1,2,10,0,0,2026-12-24T00:00:00.000Z!2027-01-21,417,373-->

### L'Hôpital's rule

- see: [L'Hôpital's rule](L'Hôpital's%20rule.md)

## references

This text incorporates [content](https://en.wikipedia.org/wiki/indeterminate_form) from [Wikipedia](Wikipedia.md) available under the [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) license.
