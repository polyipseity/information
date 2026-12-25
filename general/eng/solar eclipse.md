---
aliases:
  - annular solar eclipse
  - annular solar eclipses
  - partial solar eclipse
  - partial solar eclipses
  - solar eclipse
  - solar eclipses
  - total solar eclipse
  - total solar eclipses
tags:
  - flashcard/active/general/eng/solar_eclipse
  - language/in/English
---

# solar eclipse

```Python
# pytextgen generate module
# import ../../scripts/utility.py.md
```

A __solar eclipse__ occurs when {@{the [Moon](Moon.md) passes between [Earth](Earth.md) and the [Sun](Sun.md), thereby obscuring the view of the Sun from a small part of Earth, totally or partially}@}. Such an alignment occurs {@{approximately every six months, during the [eclipse season](eclipsee%20season.md) in its [new moon](new%20moon.md) phase}@}, when {@{the Moon is closest to the plane of [Earth's orbit](Earth's%20orbit.md)}@}. <!--SR:!2030-04-04,1533,310!2027-09-24,841,330!2028-07-01,1127,350-->

## types

The [Sun](Sun.md)'s distance from [Earth](Earth.md) is {@{about 400 times the [Moon](Moon.md)'s [distance](lunar%20distance.md), and the Sun's [diameter](diameter.md) is also about 400 times the Moon's [diameter](diameter.md)}@}. Because these ratios are approximately the same, {@{the Sun and the Moon as seen from Earth}@} appear to be {@{approximately the same size: about 0.5 [degree of arc](<degree%20(angle).md>) in [angular measure](angular%20diameter.md)}@}. <!--SR:!2027-09-22,897,330!2032-05-28,2192,330!fsrs,2028-01-14T00:00:00.000Z,469,468.69043243,1,2,3,0,0,2026-10-02T00:00:00.000Z-->

The [Moon](Moon.md)'s orbit around [Earth](Earth.md) is {@{slightly [elliptical](elliptic%20orbit.md), as is Earth's orbit around the [Sun](Sun.md)}@}. The [apparent sizes](angular%20diameter.md) of the Sun and Moon therefore {@{vary}@}. The [magnitude of an eclipse](magnitude%20of%20eclipse.md) is {@{the ratio of the apparent size of the Moon to the apparent size of the Sun during an eclipse}@}. <!--SR:!2027-05-15,781,330!2027-10-23,904,330!2030-12-18,1766,330-->

There are {@{three main types of solar eclipses: [total eclipse](#total%20eclipse), [annular eclipse](#annular%20eclipse), and [partial eclipse](#partial%20eclipse)}@}. <!--SR:!fsrs,2031-05-22T00:00:00.000Z,1658,1658.32905235,2.49272837,2,10,0,0,2026-11-06T00:00:00.000Z-->

### total eclipse

A total eclipse occurs on average {@{every 18 months}@} when {@{the dark silhouette of the [Moon](Moon.md) completely obscures the bright light of the [Sun](Sun.md)}@}, allowing {@{the much fainter [solar corona](stellar%20corona.md) to be visible}@}. During an eclipse, totality occurs {@{only along a narrow track on the surface of Earth. This narrow track is called the path of totality}@}. <!--SR:!2030-06-20,1580,310!2028-03-25,922,270!2027-03-26,742,330!2027-03-14,737,330-->

### annular eclipse

An annular eclipse, like a total eclipse, occurs when {@{the [Sun](Sun.md) and [Moon](Moon.md) are exactly in line with [Earth](Earth.md)}@}. During an annular eclipse, however, {@{the [apparent size](angular%20diameter.md) of the Moon is not large enough to completely block out the Sun}@}. Totality thus {@{does not occur; the Sun instead appears as a very bright ring, or [annulus](<annulus%20(mathematics).md>), surrounding the dark disk of the Moon}@}. Annular eclipses occur {@{once every one or two years, not annually}@}. Their name comes from {@{the [Latin](Latin.md) [root word](<root%20(linguistics).md>) _anulus_, meaning "ring", rather than _annus_, for "year"}@}. <!--SR:!fsrs,2033-01-29T00:00:00.000Z,2347,2347.1286463,1,2,10,0,0,2026-08-27T00:00:00.000Z!2028-03-21,1053,350!2028-01-28,1009,350!fsrs,2034-04-20T00:00:00.000Z,2674,2673.56801605,1,2,10,0,0,2026-12-24T00:00:00.000Z!2027-12-30,930,310-->

### partial eclipse

A partial eclipse occurs {@{about twice a year}@}, when {@{the [Sun](Sun.md) and [Moon](Moon.md) are not exactly in line with [Earth](Earth.md)}@} and {@{the Moon only partially obscures the Sun}@}. This phenomenon can usually be seen from {@{a large part of Earth outside of the track of an annular or total eclipse}@}. However, some eclipses can be seen {@{only as a partial eclipse}@}, because {@{the [umbra](umbra,%20penumbra%20and%20antumbra.md#umbra) passes above [Earth's polar regions](polar%20regions%20of%20Earth.md) and never intersects [Earth's surface](geoid.md)}@}. Partial eclipses are {@{virtually unnoticeable in terms of the Sun's brightness}@}, as {@{it takes well over 90% coverage to notice any darkening at all}@}. Even at 99%, it would be {@{no darker than [civil twilight](twilight.md#civil%20twilight)}@}. <!--SR:!fsrs,2031-06-08T00:00:00.000Z,1672,1672.10916952,2.49272837,2,10,0,0,2026-11-09T00:00:00.000Z!2027-01-25,699,330!2028-02-15,1023,350!2028-05-08,1087,350!2029-10-29,1443,310!2027-04-21,763,330!2030-11-15,1763,330!2026-12-30,686,330!2028-12-22,1266,350-->

## terminology

### eclipse phases

During {@{a [total eclipse](#total%20eclipse)}@}, there are {@{4 visual phases (excluding totality)}@}, which are called: <!--SR:!2028-02-15,1023,350!2029-02-20,1310,350-->

```Python
# pytextgen generate data
return await memorize_seq(
  __env__.cwf_sects("f2d3", "9ac1"),
  R"""
first contact: When the [Moon](Moon.md)'s limb (edge) is exactly tangential to the [Sun](Sun.md)'s limb.
second contact: Starting with [Baily's beads](Baily's%20beads.md) (caused by light shining through valleys on the [Moon](Moon.md)'s surface) and the diamond ring effect. Almost the entire disk is covered.
totality: The [Moon](Moon.md) obscures the entire disk of the [Sun](Sun.md) and only the [solar corona](stellar%20corona.md) is visible.
third contact: When the first bright light becomes visible and the [Moon](Moon.md)'s [shadow](shadow.md) is moving away from the observer. Again a diamond ring may be observed.
fourth contact: When the trailing edge of the [Moon](Moon.md) ceases to overlap with the solar disk and the eclipse ends.
""".strip().splitlines(),
)
```

<!--pytextgen generate section="f2d3"--><!-- The following content is generated at 2024-07-05T20:41:16.780710+08:00. Any edits will be overridden! -->

> 1. first contact: When the [Moon](Moon.md)'s limb (edge) is exactly tangential to the [Sun](Sun.md)'s limb.
> 2. second contact: Starting with [Baily's beads](Baily's%20beads.md) (caused by light shining through valleys on the [Moon](Moon.md)'s surface) and the diamond ring effect. Almost the entire disk is covered.
> 3. totality: The [Moon](Moon.md) obscures the entire disk of the [Sun](Sun.md) and only the [solar corona](stellar%20corona.md) is visible.
> 4. third contact: When the first bright light becomes visible and the [Moon](Moon.md)'s [shadow](shadow.md) is moving away from the observer. Again a diamond ring may be observed.
> 5. fourth contact: When the trailing edge of the [Moon](Moon.md) ceases to overlap with the solar disk and the eclipse ends.

<!--/pytextgen-->

<!--pytextgen generate section="9ac1"--><!-- The following content is generated at 2024-07-05T20:41:16.752680+08:00. Any edits will be overridden! -->

- _(begin)_→::@::←first contact: When the [Moon](Moon.md)'s limb (edge) is exactly tangential to the [Sun](Sun.md)'s limb. <!--SR:!2028-08-10,1111,310!2028-06-21,1117,350-->
- first contact: When the [Moon](Moon.md)'s limb (edge) is exactly tangential to the [Sun](Sun.md)'s limb.→::@::←second contact: Starting with [Baily's beads](Baily's%20beads.md) (caused by light shining through valleys on the [Moon](Moon.md)'s surface) and the diamond ring effect. Almost the entire disk is covered. <!--SR:!2028-03-16,893,290!2031-07-02,1913,330-->
- second contact: Starting with [Baily's beads](Baily's%20beads.md) (caused by light shining through valleys on the [Moon](Moon.md)'s surface) and the diamond ring effect. Almost the entire disk is covered.→::@::←totality: The [Moon](Moon.md) obscures the entire disk of the [Sun](Sun.md) and only the [solar corona](stellar%20corona.md) is visible. <!--SR:!2031-01-21,1725,310!2031-09-21,1968,330-->
- totality: The [Moon](Moon.md) obscures the entire disk of the [Sun](Sun.md) and only the [solar corona](stellar%20corona.md) is visible.→::@::←third contact: When the first bright light becomes visible and the [Moon](Moon.md)'s [shadow](shadow.md) is moving away from the observer. Again a diamond ring may be observed. <!--SR:!2027-02-04,602,270!2028-06-28,1124,350-->
- third contact: When the first bright light becomes visible and the [Moon](Moon.md)'s [shadow](shadow.md) is moving away from the observer. Again a diamond ring may be observed.→::@::←fourth contact: When the trailing edge of the [Moon](Moon.md) ceases to overlap with the solar disk and the eclipse ends. <!--SR:!2031-10-18,1994,330!2027-03-21,755,330-->
- fourth contact: When the trailing edge of the [Moon](Moon.md) ceases to overlap with the solar disk and the eclipse ends.→::@::←_(end)_ <!--SR:!2028-11-28,1246,350!fsrs,2031-12-04T00:00:00.000Z,1960,1959.87371981,1,2,10,0,0,2026-07-23T00:00:00.000Z-->

<!--/pytextgen-->

## predictions

### path

During a central eclipse, the [Moon](Moon.md)'s {@{[umbra](umbra,%20penumbra%20and%20antumbra.md#umbra) (or [antumbra](umbra,%20penumbra%20and%20antumbra.md#antumbra), in the case of an [annular eclipse](#annular%20eclipse)) moves rapidly from [west](west.md) to [east](east.md) across [Earth](Earth.md)}@}. Earth is also {@{[rotating](rotation.md) from west to east, at about 28 km/min at the [equator](equator.md)}@}, but as the Moon is {@{moving in the same direction as Earth's rotation at about 61 km/min}@}, the umbra almost always appears to {@{move in a roughly west–east direction across a map of Earth at the speed of the Moon's orbital velocity minus Earth's rotational velocity}@}. This also means standing on a location on Earth, the [Sun](Sun.md) {@{appears to enter the [Moon](Moon.md) from the east}@}, as {@{the [Moon](Moon.md) moves westward in the sky slower than the [Sun](Sun.md) due to the Moon's orbital velocity}@}. <!--SR:!2027-05-02,788,330!2027-11-07,806,270!fsrs,2032-04-30T00:00:00.000Z,2025,2025.26810268,1.98030797,2,10,0,0,2026-10-14T00:00:00.000Z!2030-03-17,1520,310!2028-06-29,1058,310!2027-10-22,883,310-->

## references

This text incorporates [content](https://en.wikipedia.org/wiki/solar_eclipse) from [Wikipedia](Wikipedia.md) available under the [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) license.
