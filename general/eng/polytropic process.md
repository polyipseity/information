---
aliases:
  - polytropic index
  - polytropic indexes
  - polytropic indices
  - polytropic process
  - polytropic processes
tags:
  - flashcard/active/general/eng/polytropic_process
  - language/in/English
---

# polytropic process

```Python
# pytextgen generate module
# import ../../scripts/utility.py.md
```

> __polytropic process__
>
> {@{$$pV^n = C$$}@}
>
> where
>
> - {@{$p$}@} is {@{the [pressure](pressure.md)}@}
> - {@{$V$}@} is {@{the [volume](volume.md)}@}
> - {@{$n$}@} is {@{the __polytropic index__}@}
> - {@{$C$}@} is {@{a [constant](constant%20(mathematics).md)}@} <!--SR:!2028-01-29,1169,350!2027-10-20,1091,350!2027-09-02,529,399!2027-08-20,518,399!2027-07-28,497,399!2027-09-05,531,399!2027-09-08,534,399!2027-08-18,516,399!2027-08-15,514,399-->

## relation between polytropic index and energy transfer ratio

> __relation between polytropic index and energy transfer ratio__
>
> - conditions: {@{[ideal gas](ideal%20gas.md)}@}
>
> {@{$$pV^{\gamma - K(\gamma - 1)} = C$$}@}
>
> where
>
> - {@{state variables}@}
>     - {@{$p$}@} is {@{the [pressure](pressure.md)}@}
>     - {@{$V$}@} is {@{the [volume](volume.md)}@}
>     - {@{$C$}@} is {@{a [constant](constant%20(mathematics).md)}@}
> - {@{$\gamma$}@} is {@{the [heat capacity ratio](heat%20capacity%20ratio.md)}@}
> - {@{$K = \frac{\delta Q}{\delta W}$}@} is {@{the energy transfer ratio}@}
>
> Thus, {@{the __polytropic index__}@} is {@{$n = \gamma - K(\gamma - 1)$}@}. In particular, we see the index interpolates {@{between $\gamma$ and 1}@} when $K$ {@{varies between 0 \(isentropic\) and 1 \(isothermic\)}@}. <!--SR:!2027-03-22,468,210!2030-08-07,1649,310!fsrs,2030-12-14T00:00:00.000Z,1460,1459.82864548,2.98092302,2,10,0,0,2026-12-15T00:00:00.000Z!2029-01-11,1287,310!2030-02-23,1425,349!2027-07-29,498,399!2027-09-10,536,399!2027-08-29,526,399!2027-09-03,530,399!2027-08-17,515,399!2027-08-22,519,399!2027-07-30,500,399!2027-03-25,371,379!2027-09-04,531,399!2027-08-28,525,399!2027-09-04,531,399!2027-09-09,535,399-->

The relation between polytropic index and energy transfer ratio can be derived as follows: $$\begin{aligned}
U & = \frac f 2 nRT = \frac {nRT} {\gamma - 1} \\
\\
pV & = nRT \\
pV & \propto T \\
\\
\frac {\partial Q} {\partial W} & = K \\
\frac {\partial Q - \partial W} {\partial W} & = K - 1 \\
\frac {\partial U} {\partial W} & = K - 1 \\
\frac {nR \,\mathrm dT} {(\gamma - 1) p \,\mathrm dV} & = K - 1 \\
nR \,\mathrm dT & = (K - 1)(\gamma - 1) p \,\mathrm dV \\
nR \,\mathrm dT & = (K - 1)(\gamma - 1)\frac {nRT} V \,\mathrm dV \\
\frac 1 T \,\mathrm dT & = (K - 1)(\gamma - 1) \frac 1 V \,\mathrm dV \\
\ln T & = (K - 1)(\gamma - 1) \ln V + C && \text{given }T, V > 0 \\
T & = e^C V^{(K - 1)(\gamma - 1)} \\
T & \propto V^{(K - 1)(\gamma - 1)} \\
\\
pV & \propto V^{(K - 1)(\gamma - 1)} \\
pV^{1 + (1 - K)(\gamma - 1)} & \propto 1 \\
pV^{\gamma - K(\gamma - 1)} & \propto 1 \,.
\end{aligned}$$

## relationship to ideal process

### variation of polytropic index _n_

```Python
# pytextgen generate data
from asyncer import create_task_group
from itertools import chain
headers = ("polytropic index", "effects",)
table = (
  ("_n_ < 0", "under [ideal gas law](ideal%20gas%20law.md), [heat](heat.md) and [work](work%20(physics).md) flow in the opposite direction; when [volume](volume.md) increases, [temperature](temperature.md) increases enough to increase [pressure](pressure.md) too",),
  ("_n_ = 0", "$p = C$, equivalent to [isobaric process](isobaric%20process.md); under [ideal gas law](ideal%20gas%20law.md), [heat](heat.md) and [work](work%20(physics).md) flow in opposite direction",),
  ("0 < _n_ < 1", "under [ideal gas law](ideal%20gas%20law.md), [heat](heat.md) and [work](work%20(physics).md) flow in the opposite direction; when [volume](volume.md) increases, [temperature](temperature.md) increases",),
  ("_n_ = 1", "$pV = C$; under [ideal gas law](ideal%20gas%20law.md), equivalent to [isothermic process](isothermic%20process.md), and [heat](heat.md) and [work](work%20(physics).md) flow in opposite direction",),
  ("1 < _n_ < _γ_", "under [ideal gas law](ideal%20gas%20law.md), [heat](heat.md) and [work](work%20(physics).md) flow in the opposite direction; when [volume](volume.md) increases, [temperature](temperature.md) decreases",),
  ("_n_ = _γ_", "under [ideal gas law](ideal%20gas%20law.md), equivalent to [isentropic process](isentropic%20process.md), and there is no [heat](heat.md) flow",),
  ("_γ_ < _n_ < +∞", "under [ideal gas law](ideal%20gas%20law.md), [heat](heat.md) and [work](work%20(physics).md) flow in the same direction",),
  ("_n_ = +∞", "$V = C$, equivalent to [isochoric process](isochoric%20process.md); there is no [work](work%20(physics).md)",),
)
results = []
async with create_task_group() as tg:
  results.append(tg.soonify(memorize_table)(
    __env__.cwf_sects("029f", "577a",),
    headers, table,
  ))
  results.append(tg.soonify(memorize_map)(
    __env__.cwf_sects(None, "5599", "0033",),
    items_to_map(*(row[:2] for row in table)),
  ))
return chain.from_iterable([r.value for r in results])
```

<!--pytextgen generate section="029f"--><!-- The following content is generated at 2026-01-25T23:32:19.069989+08:00. Any edits will be overridden! -->

> | polytropic index | effects                                                                                                                                                                                                                                                 |
> | ---------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
> | _n_ < 0          | under [ideal gas law](ideal%20gas%20law.md), [heat](heat.md) and [work](work%20(physics).md) flow in the opposite direction; when [volume](volume.md) increases, [temperature](temperature.md) increases enough to increase [pressure](pressure.md) too |
> | _n_ = 0          | $p = C$, equivalent to [isobaric process](isobaric%20process.md); under [ideal gas law](ideal%20gas%20law.md), [heat](heat.md) and [work](work%20(physics).md) flow in opposite direction                                                               |
> | 0 < _n_ < 1      | under [ideal gas law](ideal%20gas%20law.md), [heat](heat.md) and [work](work%20(physics).md) flow in the opposite direction; when [volume](volume.md) increases, [temperature](temperature.md) increases                                                |
> | _n_ = 1          | $pV = C$; under [ideal gas law](ideal%20gas%20law.md), equivalent to [isothermic process](isothermic%20process.md), and [heat](heat.md) and [work](work%20(physics).md) flow in opposite direction                                                      |
> | 1 < _n_ < _γ_    | under [ideal gas law](ideal%20gas%20law.md), [heat](heat.md) and [work](work%20(physics).md) flow in the opposite direction; when [volume](volume.md) increases, [temperature](temperature.md) decreases                                                |
> | _n_ = _γ_        | under [ideal gas law](ideal%20gas%20law.md), equivalent to [isentropic process](isentropic%20process.md), and there is no [heat](heat.md) flow                                                                                                          |
> | _γ_ < _n_ < +∞   | under [ideal gas law](ideal%20gas%20law.md), [heat](heat.md) and [work](work%20(physics).md) flow in the same direction                                                                                                                                 |
> | _n_ = +∞         | $V = C$, equivalent to [isochoric process](isochoric%20process.md); there is no [work](work%20(physics).md)                                                                                                                                             |

<!--/pytextgen-->

<!--pytextgen generate section="577a"--><!-- The following content is generated at 2024-01-04T20:17:52.495477+08:00. Any edits will be overridden! -->

- _(begin)_→::@::←_n_ < 0 <!--SR:!fsrs,2035-05-19T00:00:00.000Z,3102,3101.85079877,1,2,11,0,0,2026-11-20T00:00:00.000Z!2027-07-10,931,330-->
- _n_ < 0→::@::←_n_ = 0 <!--SR:!2027-07-09,1009,350!2033-04-19,2648,350-->
- _n_ = 0→::@::←0 < _n_ < 1 <!--SR:!2028-03-12,1203,350!2028-10-03,1360,350-->
- 0 < _n_ < 1→::@::←_n_ = 1 <!--SR:!2027-12-03,1125,350!2032-11-13,2441,330-->
- _n_ = 1→::@::←1 < _n_ < _γ_ <!--SR:!2028-01-23,1164,350!2027-06-15,991,350-->
- 1 < _n_ < _γ_→::@::←_n_ = _γ_ <!--SR:!2027-09-05,1055,350!2027-09-18,1065,350-->
- _n_ = _γ_→::@::←_γ_ < _n_ < +∞ <!--SR:!2027-08-31,970,330!2027-10-25,1095,350-->
- _γ_ < _n_ < +∞→::@::←_n_ = +∞ <!--SR:!2027-12-08,1128,350!2028-02-23,1189,350-->
- _n_ = +∞→::@::←_(end)_ <!--SR:!2028-02-16,1183,350!2027-07-08,1009,350-->

<!--/pytextgen-->

<!--pytextgen generate section="5599"--><!-- The following content is generated at 2024-09-13T23:15:48.088970+08:00. Any edits will be overridden! -->

- _n_ < 0:@:under [ideal gas law](ideal%20gas%20law.md), [heat](heat.md) and [work](work%20(physics).md) flow in the opposite direction; when [volume](volume.md) increases, [temperature](temperature.md) increases enough to increase [pressure](pressure.md) too <!--SR:!2027-04-21,862,290-->
- _n_ = 0:@:$p = C$, equivalent to [isobaric process](isobaric%20process.md); under [ideal gas law](ideal%20gas%20law.md), [heat](heat.md) and [work](work%20(physics).md) flow in opposite direction <!--SR:!2027-08-01,1027,350-->
- 0 < _n_ < 1:@:under [ideal gas law](ideal%20gas%20law.md), [heat](heat.md) and [work](work%20(physics).md) flow in the opposite direction; when [volume](volume.md) increases, [temperature](temperature.md) increases <!--SR:!fsrs,2031-08-28T00:00:00.000Z,1761,1761.38779578,3.98153807,2,10,0,0,2026-11-01T00:00:00.000Z-->
- _n_ = 1:@:$pV = C$; under [ideal gas law](ideal%20gas%20law.md), equivalent to [isothermic process](isothermic%20process.md), and [heat](heat.md) and [work](work%20(physics).md) flow in opposite direction <!--SR:!2027-05-14,892,330-->
- 1 < _n_ < _γ_:@:under [ideal gas law](ideal%20gas%20law.md), [heat](heat.md) and [work](work%20(physics).md) flow in the opposite direction; when [volume](volume.md) increases, [temperature](temperature.md) decreases <!--SR:!fsrs,2031-04-18T00:00:00.000Z,1576,1576.44983356,3.98153807,2,10,0,0,2026-12-24T00:00:00.000Z-->
- _n_ = _γ_:@:under [ideal gas law](ideal%20gas%20law.md), equivalent to [isentropic process](isentropic%20process.md), and there is no [heat](heat.md) flow <!--SR:!2027-11-17,1112,350-->
- _γ_ < _n_ < +∞:@:under [ideal gas law](ideal%20gas%20law.md), [heat](heat.md) and [work](work%20(physics).md) flow in the same direction <!--SR:!2033-09-16,2668,330-->
- _n_ = +∞:@:$V = C$, equivalent to [isochoric process](isochoric%20process.md); there is no [work](work%20(physics).md) <!--SR:!2027-11-16,1112,350-->

<!--/pytextgen-->

<!--pytextgen generate section="0033"--><!-- The following content is generated at 2024-09-13T23:15:48.105926+08:00. Any edits will be overridden! -->

- under [ideal gas law](ideal%20gas%20law.md), [heat](heat.md) and [work](work%20(physics).md) flow in the opposite direction; when [volume](volume.md) increases, [temperature](temperature.md) increases enough to increase [pressure](pressure.md) too:@:_n_ < 0 <!--SR:!2027-03-29,858,330-->
- $p = C$, equivalent to [isobaric process](isobaric%20process.md); under [ideal gas law](ideal%20gas%20law.md), [heat](heat.md) and [work](work%20(physics).md) flow in opposite direction:@:_n_ = 0 <!--SR:!2027-09-18,1065,350-->
- under [ideal gas law](ideal%20gas%20law.md), [heat](heat.md) and [work](work%20(physics).md) flow in the opposite direction; when [volume](volume.md) increases, [temperature](temperature.md) increases:@:0 < _n_ < 1 <!--SR:!2027-06-18,916,330-->
- $pV = C$; under [ideal gas law](ideal%20gas%20law.md), equivalent to [isothermic process](isothermic%20process.md), and [heat](heat.md) and [work](work%20(physics).md) flow in opposite direction:@:_n_ = 1 <!--SR:!2028-04-16,1230,350-->
- under [ideal gas law](ideal%20gas%20law.md), [heat](heat.md) and [work](work%20(physics).md) flow in the opposite direction; when [volume](volume.md) increases, [temperature](temperature.md) decreases:@:1 < _n_ < _γ_ <!--SR:!2027-01-21,294,290-->
- under [ideal gas law](ideal%20gas%20law.md), equivalent to [isentropic process](isentropic%20process.md), and there is no [heat](heat.md) flow:@:_n_ = _γ_ <!--SR:!2028-09-09,1344,350-->
- under [ideal gas law](ideal%20gas%20law.md), [heat](heat.md) and [work](work%20(physics).md) flow in the same direction:@:_γ_ < _n_ < +∞ <!--SR:!fsrs,2032-07-14T00:00:00.000Z,2084,2083.89189656,2.98092302,2,10,0,0,2026-10-30T00:00:00.000Z-->
- $V = C$, equivalent to [isochoric process](isochoric%20process.md); there is no [work](work%20(physics).md):@:_n_ = +∞ <!--SR:!2027-07-31,1026,350-->

<!--/pytextgen-->

## references

This text incorporates [content](https://en.wikipedia.org/wiki/polytropic_process) from [Wikipedia](Wikipedia.md) available under the [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) license.
