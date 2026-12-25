---
aliases:
  - spectral color
  - spectral colors
tags:
  - flashcard/active/general/eng/spectral_color
  - language/in/English
---

# spectral color

```Python
# pytextgen generate module
# import ../../scripts/utility.py.md
```

## data

```Python
# pytextgen generate data
from asyncer import create_task_group
from itertools import chain
headers = ("[color](color.md)", "[wavelength](wavelength.md) ([nm](nanometer.md))", "[frequency](frequency.md) ([THz](hertz.md))", "[photon energy](photon%20energy.md) ([eV](electronvolt.md))",)
table = (
  (f"{colored_block("#7f00ff")} [violet](violet%20(color).md)", "380–450", "670–790", "2.75–3.26",),
  (f"{colored_block("blue")} [blue](blue.md)", "450–485", "620–670", "2.56–2.75",),
  (f"{colored_block("cyan")} [cyan](cyan.md)", "485–500", "600–620", "2.48–2.56",),
  (f"{colored_block("#00ff00")} [green](green.md)", "500–565", "530–600", "2.19–2.48",),
  (f"{colored_block("yellow")} [yellow](yellow.md)", "565–590", "510–530", "2.10–2.19",),
  (f"{colored_block("orange")} [orange](orange%20(color).md)", "590–625", "480–510", "1.98–2.10",),
  (f"{colored_block("red")} [red](red.md)", "625–750", "400–480", "1.65–1.98",),
)
results = []
async with create_task_group() as tg:
  results.append(tg.soonify(memorize_table)(
    __env__.cwf_sects("d951", "5861",),
    headers, table,
    pretext=table[0][0], posttext=table[-1][0],
  ))
  results.append(tg.soonify(memorize_map)(
    __env__.cwf_sects(None, "948f", "679d",),
    items_to_map(*((entry[0], entry[1]) for entry in table)),
  ))
  results.append(tg.soonify(memorize_map)(
    __env__.cwf_sects(None, "da12", "3349",),
    items_to_map(*((entry[0], entry[2]) for entry in table)),
  ))
  results.append(tg.soonify(memorize_map)(
    __env__.cwf_sects(None, "5680", "e224",),
    items_to_map(*((entry[0], entry[3]) for entry in table)),
  ))
return chain.from_iterable([r.value for r in results])
```

The spectral colors have a range of {@{[wavelength](wavelength.md) 380–750 [nm](nanometer.md), [frequency](frequency.md) 790–400 [THz](hertz.md), and [photon energy](photon%20energy.md) 3.26–1.65 [eV](electronvolt.md)}@}. These values are {@{approximations as the spectrum is continuous without clear boundaries}@}. <!--SR:!fsrs,2029-05-19T00:00:00.000Z,1014,1013.93210544,6.98338322,2,10,0,0,2026-08-09T00:00:00.000Z!2032-10-04,2670,350-->

<!--pytextgen generate section="d951"--><!-- The following content is generated at 2026-01-25T23:32:19.238022+08:00. Any edits will be overridden! -->

> | [color](color.md)                                                                                                                                                                                                          | [wavelength](wavelength.md) ([nm](nanometer.md)) | [frequency](frequency.md) ([THz](hertz.md)) | [photon energy](photon%20energy.md) ([eV](electronvolt.md)) |
> | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------ | ------------------------------------------- | ----------------------------------------------------------- |
> | <span style="background-color:#7f00ff;border:1px solid black;color:white;display:inline-block;height:1.25em;line-height:1.25;margin:1px 0;min-width:1.25em;text-align:center;">&nbsp;</span> [violet](violet%20(color).md) | 380–450                                          | 670–790                                     | 2.75–3.26                                                   |
> | <span style="background-color:blue;border:1px solid black;color:white;display:inline-block;height:1.25em;line-height:1.25;margin:1px 0;min-width:1.25em;text-align:center;">&nbsp;</span> [blue](blue.md)                  | 450–485                                          | 620–670                                     | 2.56–2.75                                                   |
> | <span style="background-color:cyan;border:1px solid black;color:white;display:inline-block;height:1.25em;line-height:1.25;margin:1px 0;min-width:1.25em;text-align:center;">&nbsp;</span> [cyan](cyan.md)                  | 485–500                                          | 600–620                                     | 2.48–2.56                                                   |
> | <span style="background-color:#00ff00;border:1px solid black;color:white;display:inline-block;height:1.25em;line-height:1.25;margin:1px 0;min-width:1.25em;text-align:center;">&nbsp;</span> [green](green.md)             | 500–565                                          | 530–600                                     | 2.19–2.48                                                   |
> | <span style="background-color:yellow;border:1px solid black;color:white;display:inline-block;height:1.25em;line-height:1.25;margin:1px 0;min-width:1.25em;text-align:center;">&nbsp;</span> [yellow](yellow.md)            | 565–590                                          | 510–530                                     | 2.10–2.19                                                   |
> | <span style="background-color:orange;border:1px solid black;color:white;display:inline-block;height:1.25em;line-height:1.25;margin:1px 0;min-width:1.25em;text-align:center;">&nbsp;</span> [orange](orange%20(color).md)  | 590–625                                          | 480–510                                     | 1.98–2.10                                                   |
> | <span style="background-color:red;border:1px solid black;color:white;display:inline-block;height:1.25em;line-height:1.25;margin:1px 0;min-width:1.25em;text-align:center;">&nbsp;</span> [red](red.md)                     | 625–750                                          | 400–480                                     | 1.65–1.98                                                   |

<!--/pytextgen-->

<!--pytextgen generate section="5861"--><!-- The following content is generated at 2024-03-07T00:24:26.039449+08:00. Any edits will be overridden! -->

- _(<span style="background-color:#7f00ff;border:1px solid black;color:white;display:inline-block;height:1.25em;line-height:1.25;margin:1px 0;min-width:1.25em;text-align:center;">&nbsp;</span> [violet](violet%20(color).md))_→::@::←<span style="background-color:#7f00ff;border:1px solid black;color:white;display:inline-block;height:1.25em;line-height:1.25;margin:1px 0;min-width:1.25em;text-align:center;">&nbsp;</span> [violet](violet%20(color).md) <!--SR:!2032-08-15,2630,350!2032-09-10,2648,350-->
- <span style="background-color:#7f00ff;border:1px solid black;color:white;display:inline-block;height:1.25em;line-height:1.25;margin:1px 0;min-width:1.25em;text-align:center;">&nbsp;</span> [violet](violet%20(color).md)→::@::←<span style="background-color:blue;border:1px solid black;color:white;display:inline-block;height:1.25em;line-height:1.25;margin:1px 0;min-width:1.25em;text-align:center;">&nbsp;</span> [blue](blue.md) <!--SR:!2030-07-16,1878,330!2032-12-18,2729,350-->
- <span style="background-color:blue;border:1px solid black;color:white;display:inline-block;height:1.25em;line-height:1.25;margin:1px 0;min-width:1.25em;text-align:center;">&nbsp;</span> [blue](blue.md)→::@::←<span style="background-color:cyan;border:1px solid black;color:white;display:inline-block;height:1.25em;line-height:1.25;margin:1px 0;min-width:1.25em;text-align:center;">&nbsp;</span> [cyan](cyan.md) <!--SR:!2027-06-12,1099,310!2028-01-04,1193,310-->
- <span style="background-color:cyan;border:1px solid black;color:white;display:inline-block;height:1.25em;line-height:1.25;margin:1px 0;min-width:1.25em;text-align:center;">&nbsp;</span> [cyan](cyan.md)→::@::←<span style="background-color:#00ff00;border:1px solid black;color:white;display:inline-block;height:1.25em;line-height:1.25;margin:1px 0;min-width:1.25em;text-align:center;">&nbsp;</span> [green](green.md) <!--SR:!fsrs,2032-09-27T00:00:00.000Z,2128,2128.31278008,2.98092302,2,10,0,0,2026-11-30T00:00:00.000Z!fsrs,2032-06-13T00:00:00.000Z,1998,1998.33364025,3.99122837,2,11,0,0,2026-12-24T00:00:00.000Z-->
- <span style="background-color:#00ff00;border:1px solid black;color:white;display:inline-block;height:1.25em;line-height:1.25;margin:1px 0;min-width:1.25em;text-align:center;">&nbsp;</span> [green](green.md)→::@::←<span style="background-color:yellow;border:1px solid black;color:white;display:inline-block;height:1.25em;line-height:1.25;margin:1px 0;min-width:1.25em;text-align:center;">&nbsp;</span> [yellow](yellow.md) <!--SR:!2028-07-13,1296,310!2032-07-02,2594,350-->
- <span style="background-color:yellow;border:1px solid black;color:white;display:inline-block;height:1.25em;line-height:1.25;margin:1px 0;min-width:1.25em;text-align:center;">&nbsp;</span> [yellow](yellow.md)→::@::←<span style="background-color:orange;border:1px solid black;color:white;display:inline-block;height:1.25em;line-height:1.25;margin:1px 0;min-width:1.25em;text-align:center;">&nbsp;</span> [orange](orange%20(color).md) <!--SR:!2032-09-09,2647,350!2030-10-19,1950,330-->
- <span style="background-color:orange;border:1px solid black;color:white;display:inline-block;height:1.25em;line-height:1.25;margin:1px 0;min-width:1.25em;text-align:center;">&nbsp;</span> [orange](orange%20(color).md)→::@::←<span style="background-color:red;border:1px solid black;color:white;display:inline-block;height:1.25em;line-height:1.25;margin:1px 0;min-width:1.25em;text-align:center;">&nbsp;</span> [red](red.md) <!--SR:!2032-06-04,2570,350!2032-06-16,2581,350-->
- <span style="background-color:red;border:1px solid black;color:white;display:inline-block;height:1.25em;line-height:1.25;margin:1px 0;min-width:1.25em;text-align:center;">&nbsp;</span> [red](red.md)→::@::←_(<span style="background-color:red;border:1px solid black;color:white;display:inline-block;height:1.25em;line-height:1.25;margin:1px 0;min-width:1.25em;text-align:center;">&nbsp;</span> [red](red.md))_ <!--SR:!fsrs,2033-03-19T00:00:00.000Z,2353,2352.54768188,2.49272837,2,11,0,0,2026-10-09T00:00:00.000Z!2032-11-21,2708,350-->

<!--/pytextgen-->

### color–wavelength (nm)

<!--pytextgen generate section="948f"--><!-- The following content is generated at 2024-03-08T00:40:16.696044+08:00. Any edits will be overridden! -->

- <span style="background-color:#7f00ff;border:1px solid black;color:white;display:inline-block;height:1.25em;line-height:1.25;margin:1px 0;min-width:1.25em;text-align:center;">&nbsp;</span> [violet](violet%20(color).md):@:380–450 <!--SR:!fsrs,2028-01-18T00:00:00.000Z,528,528.01245234,8.48672837,2,9,0,0,2026-08-08T00:00:00.000Z-->
- <span style="background-color:blue;border:1px solid black;color:white;display:inline-block;height:1.25em;line-height:1.25;margin:1px 0;min-width:1.25em;text-align:center;">&nbsp;</span> [blue](blue.md):@:450–485 <!--SR:!2028-03-08,773,190-->
- <span style="background-color:cyan;border:1px solid black;color:white;display:inline-block;height:1.25em;line-height:1.25;margin:1px 0;min-width:1.25em;text-align:center;">&nbsp;</span> [cyan](cyan.md):@:485–500 <!--SR:!2027-07-08,434,170-->
- <span style="background-color:#00ff00;border:1px solid black;color:white;display:inline-block;height:1.25em;line-height:1.25;margin:1px 0;min-width:1.25em;text-align:center;">&nbsp;</span> [green](green.md):@:500–565 <!--SR:!fsrs,2028-07-25T00:00:00.000Z,662,661.86888669,7.98399827,2,9,0,0,2026-10-02T00:00:00.000Z-->
- <span style="background-color:yellow;border:1px solid black;color:white;display:inline-block;height:1.25em;line-height:1.25;margin:1px 0;min-width:1.25em;text-align:center;">&nbsp;</span> [yellow](yellow.md):@:565–590 <!--SR:!2027-03-02,366,190-->
- <span style="background-color:orange;border:1px solid black;color:white;display:inline-block;height:1.25em;line-height:1.25;margin:1px 0;min-width:1.25em;text-align:center;">&nbsp;</span> [orange](orange%20(color).md):@:590–625 <!--SR:!fsrs,2027-04-11T00:00:00.000Z,226,225.54021371,9.98522837,2,8,0,0,2026-08-28T00:00:00.000Z-->
- <span style="background-color:red;border:1px solid black;color:white;display:inline-block;height:1.25em;line-height:1.25;margin:1px 0;min-width:1.25em;text-align:center;">&nbsp;</span> [red](red.md):@:625–750 <!--SR:!2030-06-06,1543,250-->

<!--/pytextgen-->

<!--pytextgen generate section="679d"--><!-- The following content is generated at 2024-03-08T00:40:16.942509+08:00. Any edits will be overridden! -->

- 380–450:@:<span style="background-color:#7f00ff;border:1px solid black;color:white;display:inline-block;height:1.25em;line-height:1.25;margin:1px 0;min-width:1.25em;text-align:center;">&nbsp;</span> [violet](violet%20(color).md) <!--SR:!2034-04-28,2982,363-->
- 450–485:@:<span style="background-color:blue;border:1px solid black;color:white;display:inline-block;height:1.25em;line-height:1.25;margin:1px 0;min-width:1.25em;text-align:center;">&nbsp;</span> [blue](blue.md) <!--SR:!2027-01-31,723,263-->
- 485–500:@:<span style="background-color:cyan;border:1px solid black;color:white;display:inline-block;height:1.25em;line-height:1.25;margin:1px 0;min-width:1.25em;text-align:center;">&nbsp;</span> [cyan](cyan.md) <!--SR:!2027-10-06,829,223-->
- 500–565:@:<span style="background-color:#00ff00;border:1px solid black;color:white;display:inline-block;height:1.25em;line-height:1.25;margin:1px 0;min-width:1.25em;text-align:center;">&nbsp;</span> [green](green.md) <!--SR:!fsrs,2032-06-17T00:00:00.000Z,2049,2048.58502107,3.33113829,2,10,0,0,2026-11-07T00:00:00.000Z-->
- 565–590:@:<span style="background-color:yellow;border:1px solid black;color:white;display:inline-block;height:1.25em;line-height:1.25;margin:1px 0;min-width:1.25em;text-align:center;">&nbsp;</span> [yellow](yellow.md) <!--SR:!2028-02-28,732,223-->
- 590–625:@:<span style="background-color:orange;border:1px solid black;color:white;display:inline-block;height:1.25em;line-height:1.25;margin:1px 0;min-width:1.25em;text-align:center;">&nbsp;</span> [orange](orange%20(color).md) <!--SR:!2028-10-31,1045,223-->
- 625–750:@:<span style="background-color:red;border:1px solid black;color:white;display:inline-block;height:1.25em;line-height:1.25;margin:1px 0;min-width:1.25em;text-align:center;">&nbsp;</span> [red](red.md) <!--SR:!fsrs,2035-03-14T00:00:00.000Z,3111,3111.15667953,1,2,11,0,0,2026-09-06T00:00:00.000Z-->

<!--/pytextgen-->

### color–frequency (THz)

<!--pytextgen generate section="da12"--><!-- The following content is generated at 2024-01-04T20:17:52.799153+08:00. Any edits will be overridden! -->

- <span style="background-color:#7f00ff;border:1px solid black;color:white;display:inline-block;height:1.25em;line-height:1.25;margin:1px 0;min-width:1.25em;text-align:center;">&nbsp;</span> [violet](violet%20(color).md):@:670–790 <!--SR:!fsrs,2030-02-13T00:00:00.000Z,1158,1157.73633159,6.98338322,2,10,0,0,2026-12-13T00:00:00.000Z-->
- <span style="background-color:blue;border:1px solid black;color:white;display:inline-block;height:1.25em;line-height:1.25;margin:1px 0;min-width:1.25em;text-align:center;">&nbsp;</span> [blue](blue.md):@:620–670 <!--SR:!2027-08-05,566,170-->
- <span style="background-color:cyan;border:1px solid black;color:white;display:inline-block;height:1.25em;line-height:1.25;margin:1px 0;min-width:1.25em;text-align:center;">&nbsp;</span> [cyan](cyan.md):@:600–620 <!--SR:!fsrs,2027-04-09T00:00:00.000Z,159,158.83188676,9.97047151,2,8,0,0,2026-11-01T00:00:00.000Z-->
- <span style="background-color:#00ff00;border:1px solid black;color:white;display:inline-block;height:1.25em;line-height:1.25;margin:1px 0;min-width:1.25em;text-align:center;">&nbsp;</span> [green](green.md):@:530–600 <!--SR:!fsrs,2027-03-30T00:00:00.000Z,197,196.71845017,9.48734342,2,8,0,0,2026-09-14T00:00:00.000Z-->
- <span style="background-color:yellow;border:1px solid black;color:white;display:inline-block;height:1.25em;line-height:1.25;margin:1px 0;min-width:1.25em;text-align:center;">&nbsp;</span> [yellow](yellow.md):@:510–530 <!--SR:!fsrs,2028-02-20T00:00:00.000Z,432,432.19423563,8.48672837,2,9,0,0,2026-12-15T00:00:00.000Z-->
- <span style="background-color:orange;border:1px solid black;color:white;display:inline-block;height:1.25em;line-height:1.25;margin:1px 0;min-width:1.25em;text-align:center;">&nbsp;</span> [orange](orange%20(color).md):@:480–510 <!--SR:!2028-01-03,613,170-->
- <span style="background-color:red;border:1px solid black;color:white;display:inline-block;height:1.25em;line-height:1.25;margin:1px 0;min-width:1.25em;text-align:center;">&nbsp;</span> [red](red.md):@:400–480 <!--SR:!fsrs,2028-07-10T00:00:00.000Z,578,577.70152242,6.98338322,2,9,0,0,2026-12-10T00:00:00.000Z-->

<!--/pytextgen-->

<!--pytextgen generate section="3349"--><!-- The following content is generated at 2024-01-04T20:17:52.754609+08:00. Any edits will be overridden! -->

- 670–790:@:<span style="background-color:#7f00ff;border:1px solid black;color:white;display:inline-block;height:1.25em;line-height:1.25;margin:1px 0;min-width:1.25em;text-align:center;">&nbsp;</span> [violet](violet%20(color).md) <!--SR:!2031-04-18,1909,323-->
- 620–670:@:<span style="background-color:blue;border:1px solid black;color:white;display:inline-block;height:1.25em;line-height:1.25;margin:1px 0;min-width:1.25em;text-align:center;">&nbsp;</span> [blue](blue.md) <!--SR:!2030-03-28,1638,323-->
- 600–620:@:<span style="background-color:cyan;border:1px solid black;color:white;display:inline-block;height:1.25em;line-height:1.25;margin:1px 0;min-width:1.25em;text-align:center;">&nbsp;</span> [cyan](cyan.md) <!--SR:!2027-10-21,836,243-->
- 530–600:@:<span style="background-color:#00ff00;border:1px solid black;color:white;display:inline-block;height:1.25em;line-height:1.25;margin:1px 0;min-width:1.25em;text-align:center;">&nbsp;</span> [green](green.md) <!--SR:!2029-05-25,1121,263-->
- 510–530:@:<span style="background-color:yellow;border:1px solid black;color:white;display:inline-block;height:1.25em;line-height:1.25;margin:1px 0;min-width:1.25em;text-align:center;">&nbsp;</span> [yellow](yellow.md) <!--SR:!fsrs,2030-05-15T00:00:00.000Z,1387,1386.74061118,5.33236839,2,10,0,0,2026-07-28T00:00:00.000Z-->
- 480–510:@:<span style="background-color:orange;border:1px solid black;color:white;display:inline-block;height:1.25em;line-height:1.25;margin:1px 0;min-width:1.25em;text-align:center;">&nbsp;</span> [orange](orange%20(color).md) <!--SR:!fsrs,2028-09-28T00:00:00.000Z,737,737.38285558,7.99971587,2,10,0,0,2026-09-22T00:00:00.000Z-->
- 400–480:@:<span style="background-color:red;border:1px solid black;color:white;display:inline-block;height:1.25em;line-height:1.25;margin:1px 0;min-width:1.25em;text-align:center;">&nbsp;</span> [red](red.md) <!--SR:!2033-02-03,2457,303-->

<!--/pytextgen-->

### color–photon energy (eV)

<!--pytextgen generate section="5680"--><!-- The following content is generated at 2024-01-04T20:17:52.725602+08:00. Any edits will be overridden! -->

- <span style="background-color:#7f00ff;border:1px solid black;color:white;display:inline-block;height:1.25em;line-height:1.25;margin:1px 0;min-width:1.25em;text-align:center;">&nbsp;</span> [violet](violet%20(color).md):@:2.75–3.26 <!--SR:!2027-11-06,871,230-->
- <span style="background-color:blue;border:1px solid black;color:white;display:inline-block;height:1.25em;line-height:1.25;margin:1px 0;min-width:1.25em;text-align:center;">&nbsp;</span> [blue](blue.md):@:2.56–2.75 <!--SR:!fsrs,2027-08-01T00:00:00.000Z,243,243.2951066,9.96552075,2,9,0,0,2026-12-01T00:00:00.000Z-->
- <span style="background-color:cyan;border:1px solid black;color:white;display:inline-block;height:1.25em;line-height:1.25;margin:1px 0;min-width:1.25em;text-align:center;">&nbsp;</span> [cyan](cyan.md):@:2.48–2.56 <!--SR:!2028-06-16,1126,230-->
- <span style="background-color:#00ff00;border:1px solid black;color:white;display:inline-block;height:1.25em;line-height:1.25;margin:1px 0;min-width:1.25em;text-align:center;">&nbsp;</span> [green](green.md):@:2.19–2.48 <!--SR:!fsrs,2026-12-28T00:00:00.000Z,179,178.99526015,9.98522837,2,8,0,0,2026-07-02T00:00:00.000Z-->
- <span style="background-color:yellow;border:1px solid black;color:white;display:inline-block;height:1.25em;line-height:1.25;margin:1px 0;min-width:1.25em;text-align:center;">&nbsp;</span> [yellow](yellow.md):@:2.10–2.19 <!--SR:!2027-03-21,492,210-->
- <span style="background-color:orange;border:1px solid black;color:white;display:inline-block;height:1.25em;line-height:1.25;margin:1px 0;min-width:1.25em;text-align:center;">&nbsp;</span> [orange](orange%20(color).md):@:1.98–2.10 <!--SR:!2028-02-06,620,190-->
- <span style="background-color:red;border:1px solid black;color:white;display:inline-block;height:1.25em;line-height:1.25;margin:1px 0;min-width:1.25em;text-align:center;">&nbsp;</span> [red](red.md):@:1.65–1.98 <!--SR:!2027-08-13,470,170-->

<!--/pytextgen-->

<!--pytextgen generate section="e224"--><!-- The following content is generated at 2024-01-04T20:17:52.828152+08:00. Any edits will be overridden! -->

- 2.75–3.26:@:<span style="background-color:#7f00ff;border:1px solid black;color:white;display:inline-block;height:1.25em;line-height:1.25;margin:1px 0;min-width:1.25em;text-align:center;">&nbsp;</span> [violet](violet%20(color).md) <!--SR:!fsrs,2034-12-18T00:00:00.000Z,3048,3048.20856804,1,2,11,0,0,2026-08-14T00:00:00.000Z-->
- 2.56–2.75:@:<span style="background-color:blue;border:1px solid black;color:white;display:inline-block;height:1.25em;line-height:1.25;margin:1px 0;min-width:1.25em;text-align:center;">&nbsp;</span> [blue](blue.md) <!--SR:!2028-12-04,1216,283-->
- 2.48–2.56:@:<span style="background-color:cyan;border:1px solid black;color:white;display:inline-block;height:1.25em;line-height:1.25;margin:1px 0;min-width:1.25em;text-align:center;">&nbsp;</span> [cyan](cyan.md) <!--SR:!2028-07-24,1054,263-->
- 2.19–2.48:@:<span style="background-color:#00ff00;border:1px solid black;color:white;display:inline-block;height:1.25em;line-height:1.25;margin:1px 0;min-width:1.25em;text-align:center;">&nbsp;</span> [green](green.md) <!--SR:!2027-04-17,497,223-->
- 2.10–2.19:@:<span style="background-color:yellow;border:1px solid black;color:white;display:inline-block;height:1.25em;line-height:1.25;margin:1px 0;min-width:1.25em;text-align:center;">&nbsp;</span> [yellow](yellow.md) <!--SR:!fsrs,2029-12-28T00:00:00.000Z,1100,1099.7956597,6.50121587,2,10,0,0,2026-12-24T00:00:00.000Z-->
- 1.98–2.10:@:<span style="background-color:orange;border:1px solid black;color:white;display:inline-block;height:1.25em;line-height:1.25;margin:1px 0;min-width:1.25em;text-align:center;">&nbsp;</span> [orange](orange%20(color).md) <!--SR:!2030-04-25,1560,263-->
- 1.65–1.98:@:<span style="background-color:red;border:1px solid black;color:white;display:inline-block;height:1.25em;line-height:1.25;margin:1px 0;min-width:1.25em;text-align:center;">&nbsp;</span> [red](red.md) <!--SR:!2033-11-20,2761,343-->

<!--/pytextgen-->

## references

This text incorporates [content](https://en.wikipedia.org/wiki/spectral_color) from [Wikipedia](Wikipedia.md) available under the [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) license.
