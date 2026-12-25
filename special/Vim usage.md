---
aliases:
  - Vim help
  - Vim usage
tags:
  - flashcard/active/special/Vim_usage
  - language/in/English
---

# Vim usage

See also [Vim help files](https://vimhelp.org/).

- help with \[subject\] ::@:: - :h[elp] [subject] <br/> - &lt;F1&gt; <br/> - &lt;Help&gt; <!--SR:!2034-10-11,3196,333!2028-09-10,1601,353-->

## autocomplete

- cycle forward ::@:: \<Tab\> <!--SR:!fsrs,2036-02-22T00:00:00.000Z,3536,3536.09111393,1,2,11,0,0,2026-06-18T00:00:00.000Z!2035-10-19,3569,348-->
- cycle backward ::@:: \<Ctrl\>+p <!--SR:!2036-01-06,3641,348!fsrs,2034-12-16T00:00:00.000Z,2961,2960.95758124,2.08036947,2,11,0,0,2026-11-07T00:00:00.000Z-->
- show possibilities ::@:: \<Ctrl\>+d <!--SR:!2028-09-13,1179,213!2028-08-11,983,248-->

## pattern

- repeat (N=1) times ::@:: (N) <a id="^repeatN"></a>^repeatN <!--SR:!2029-06-04,1739,333!2029-06-18,1841,368-->

## motion

- left ::@:: \[[repeat N](#^repeatN)\]h <!--SR:!2029-07-28,1874,368!2032-02-22,2511,328-->
- down ::@:: \[[repeat N](#^repeatN)\]j <!--SR:!2028-11-22,1658,353!2035-07-24,3506,348-->
- up ::@:: \[[repeat N](#^repeatN)\]k <!--SR:!2028-01-23,1226,290!2028-05-19,1350,307-->
- right ::@:: \[[repeat N](#^repeatN)\]l <!--SR:!2027-07-12,1243,348!fsrs,2035-11-09T00:00:00.000Z,3379,3378.55522656,1,2,11,0,0,2026-08-09T00:00:00.000Z-->
- before next word ::@:: \[[repeat N](#^repeatN)\]w <!--SR:!2027-12-06,1031,273!2027-04-26,1016,288-->
- end of current word ::@:: \[[repeat N](#^repeatN)\]e <!--SR:!2031-10-19,2198,333!2028-09-16,1605,353-->
- beginning of line ::@:: 0 <!--SR:!2028-05-15,1501,350!2028-09-11,1601,353-->
- end of line ::@:: $ <!--SR:!2028-05-19,1509,353!2028-09-06,1598,353-->
- line \[N=(last)\] ::@:: \[N\]G <!--SR:!2028-12-01,1555,310!2035-12-06,3506,333-->
- line \[N=1\] ::@:: \[N\]gg <!--SR:!2027-02-14,1061,333!2031-09-21,2181,333-->
- matching character ::@:: % <!--SR:!2028-07-13,1358,293!2032-12-08,2731,333-->

## write and quit

- quit current buffer ::@:: :q\[uit\]\<Enter\> <!--SR:!fsrs,2037-05-26T00:00:00.000Z,3811,3810.57166458,1,2,11,0,0,2026-12-19T00:00:00.000Z!2032-12-20,2707,333-->
- quit current buffer, discard changes ::@:: :q\[uit\]!\<Enter\> <!--SR:!2028-03-29,1469,353!2034-02-13,3074,333-->
- write \[range=%\] to \[file=(current)\] ::@:: :\[range\]w\[rite\]\[!\] \[file\]\<Enter\> <!--SR:!2028-07-26,1327,293!2029-05-13,1812,368-->
- write to \[file=(current)\] and quit ::@:: :wq[!] \[file\]\<Enter\> <!--SR:!2027-03-14,1081,333!2028-03-09,1367,348-->

## insert

- quit insert mode ::@:: \<Esc\> <!--SR:!2028-08-28,1591,353!2028-05-13,1504,353-->
- insert before cursor ::@:: \[[repeat N](#^repeatN)\]i <!--SR:!2034-05-25,3149,333!fsrs,2035-12-25T00:00:00.000Z,3411,3411.32573735,1,2,11,0,0,2026-08-23T00:00:00.000Z-->
- insert after cursor ::@:: \[[repeat N](#^repeatN)\]a <!--SR:!fsrs,2037-11-22T00:00:00.000Z,3991,3990.65216004,1,2,11,0,0,2026-12-19T00:00:00.000Z!2035-11-03,3584,348-->
- insert after end of line ::@:: \[[repeat N](#^repeatN)\]A <!--SR:!2032-06-08,2438,293!2027-06-24,1158,333-->
- change text from cursor to ([motion](#motion)) ::@:: c([motion](#motion)) <!--SR:!2033-08-15,2945,333!2033-03-07,2805,333-->
- insert lines below cursor ::@:: \[[repeat N](#^repeatN)\]o <!--SR:!2034-04-30,2919,293!2027-08-23,1220,313-->
- insert lines above cursor ::@:: \[[repeat N](#^repeatN)\]O <!--SR:!2034-05-21,3146,333!2033-11-04,2996,333-->

## replace

- exit replace mode ::@:: ([replace](#replace))\<Esc\> <!--SR:!2028-04-02,1472,353!2029-10-09,1932,368-->
- replace with (char) ::@:: \[[repeat N](#^repeatN)\]r(char) <!--SR:!2027-11-02,1241,293!2036-01-29,3558,333-->
- enter replace mode ::@:: \[[repeat N](#^repeatN)\]R <!--SR:!2033-11-25,3013,333!2034-09-28,3208,333-->

## visual

- exit visual mode ::@:: ([visual](#visual))\<Esc\> <!--SR:!2028-02-04,1339,348!2029-08-21,1893,368-->
- highlight characters ::@:: v <!--SR:!fsrs,2036-12-15T00:00:00.000Z,3817,3817.32655493,1,2,11,0,0,2026-07-04T00:00:00.000Z!2035-12-17,3624,348-->
- highlight lines ::@:: V <!--SR:!2027-05-17,1126,293!2030-11-26,1882,288-->
- highlight block ::@:: \<Ctrl\>+v <!--SR:!2028-10-22,1218,273!2027-12-19,1304,348-->
- copy highlight into \["register=(latest)\] ::@:: ([visual](#visual))\["register\]y <!--SR:!2028-02-01,1235,293!2027-07-07,1059,288-->

## edit

- delete under cursor ::@:: - \[[repeat N](#^repeatN)\]x <br/> - \[[repeat N](#^repeatN)\]Delete <!--SR:!2029-05-14,1812,367!2032-09-16,2499,328-->
- delete from cursor to ([motion](#motion)) ::@:: d([motion](#motion)) <!--SR:!2027-08-21,1197,330!2027-08-28,1204,333-->
- delete lines ::@:: \[[repeat N](#^repeatN)\]dd <!--SR:!2028-09-23,1610,353!2035-11-25,3606,348-->
- undo ::@:: \[[repeat N](#^repeatN)\]u <!--SR:!2028-12-13,1627,333!2031-11-11,2215,333-->
- restore last changed line ::@:: U <!--SR:!2036-02-15,3570,333!2036-08-30,3836,348-->
- copy from cursor to (motion) into \["register=(latest)\] ::@:: \["register\]y(motion) <!--SR:!fsrs,2033-02-14T02:05:44.891Z,2443,2442.56315879,2.83083076,2,11,0,0,2026-06-08T02:05:44.891Z!fsrs,2036-01-25T00:00:00.000Z,3434,3434.24042033,1,2,11,0,0,2026-08-31T00:00:00.000Z-->
- paste \["register=(latest)\] after cursor ::@:: \[[repeat N](#^repeatN)\]\["register\]p <!--SR:!2035-09-08,3528,347!2029-05-25,1822,368-->
- paste \["register=(latest)\] before cursor ::@:: \[[repeat N](#^repeatN)\]\["register\]P <!--SR:!fsrs,2037-12-14T00:00:00.000Z,4006,4005.64619279,1,2,11,0,0,2026-12-26T00:00:00.000Z!2035-07-25,3505,347-->

## search and substitute

- search forward for \[N=1\]th occurence of (pattern) with \[offset\] ::@:: \[N\]/(pattern)\[/\]\[offset\]\<Enter\> <!--SR:!2033-02-22,2800,333!2034-04-08,2899,293-->
- search backward for \[N=1\]th occurence of (pattern) with \[offset\] ::@:: \[N\]?(pattern)\[?\]\[offset\]\<Enter\> <!--SR:!2027-05-03,1066,270!2035-09-17,3537,348-->
- repeat last search ::@:: n <!--SR:!2027-02-27,1125,333!2035-05-20,3470,348-->
- repeat last search reversed ::@:: N <!--SR:!2032-11-23,2731,333!2027-07-07,1088,288-->
- repeat last search forward ::@:: /\<Enter\> <!--SR:!2027-06-26,1080,293!2027-09-29,1159,293-->
- repeat last search backward ::@:: ?\<Enter\> <!--SR:!2029-10-17,1826,313!2031-11-16,2257,288-->
- substitute (pattern) with (string) in \[range=.\] with \[flags\] ::@:: :\[range\]s\[ubstitute\]/(pattern)/(string)/\[flags\]\<Enter\> <!--SR:!2031-02-08,2118,293!fsrs,2037-06-11T00:00:00.000Z,3822,3822.37943506,1,2,11,0,0,2026-12-24T00:00:00.000Z-->

## command

- show filepath and cursor position ::@:: \<Ctrl\>+g <!--SR:!2033-06-25,2723,308!2027-03-17,520,168-->
- execute (command) in shell ::@:: :!(command)\<Enter\> <!--SR:!2028-07-16,1257,273!2034-10-22,3207,333-->

## options

- show ([option](#list%20of%20options)) value ::@:: :se\[t\] ([option](#list%20of%20options))?\<Enter\> <!--SR:!2027-07-23,1071,293!fsrs,2035-11-18T00:00:00.000Z,3381,3380.61364012,1,2,11,0,0,2026-08-16T00:00:00.000Z-->
- set boolean but show non-boolean ([option](#list%20of%20options)) ::@:: :se\[t\] ([option](#list%20of%20options))\<Enter\> <!--SR:!fsrs,2037-06-16T00:00:00.000Z,3876,3876.18260216,1,2,11,0,0,2026-11-05T00:00:00.000Z!2030-07-02,1856,288-->
- unset boolean ([option](#list%20of%20options)) ::@:: :se\[t\] no([option](#list%20of%20options))\<Enter\> <!--SR:!2032-10-10,2461,293!2028-12-07,1669,353-->
- invert boolean ([option](#list%20of%20options)) ::@:: :se\[t\] inv([option](#list%20of%20options))\<Enter\> <!--SR:!2031-07-03,2051,333!2033-11-17,3006,333-->

### list of options

- ignorecase, ic ::@:: ignore case in search <!--SR:!2035-03-31,3429,348!2035-12-12,3619,348-->
- incsearch, is ::@:: highlight while typing search <!--SR:!2033-02-23,2801,333!2029-06-03,1487,273-->
- hlsearch, hls ::@:: highlight last search matches <!--SR:!2033-06-30,2904,330!2035-09-27,3547,348-->
