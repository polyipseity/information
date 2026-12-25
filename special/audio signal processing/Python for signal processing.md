---
aliases:
  - Python for signal processing
tags:
  - flashcard/active/special/audio_signal_processing/Python_for_signal_processing
  - language/in/English
---

# Python for signal processing

- see: [general/Python](../../general/Python%20(programming%20language).md)

[Python](../../general/Python%20(programming%20language).md) is {@{a programming language}@}. Have you tried {@{searching for documentation and reading them}@}? <!--SR:!2028-07-25,1124,350!2029-02-19,1289,350-->

## NumPy

NumPy \(`numpy`\) is {@{a Python library allowing one to manipulate arrays of numbers}@}. Its documentation is available on {@{<https://numpy.org/doc/>}@}. <!--SR:!2028-12-30,1254,359!2029-05-13,1362,359-->

## matplotlib

`matplotlib` is {@{a Python library allowing one to visualize numbers}@}. Its documentation is available on {@{<https://matplotlib.org/stable/api/>}@}. <!--SR:!2028-10-03,1184,359!2029-03-27,1324,359-->

## complex number

Python has {@{builtin support (no libraries needed) for complex numbers}@}. The imaginary unit is {@{denoted `j`}@}. To create a complex number, write code {@{as if you are writing the complex number in other contexts (e.g. `4 + 2j`)}@}. It can be used with {@{[NumPy](#NumPy) and [`matplotlib`](#matplotlib)}@}. <!--SR:!2029-09-20,1461,359!2029-12-31,1540,359!2029-05-14,1358,359!2029-07-24,1415,359-->

## useful functions

- Fourier transform ::@:: [`numpy.fft`](https://numpy.org/doc/stable/reference/routines.fft.html), [`numpy.fft.fft`](https://numpy.org/doc/stable/reference/generated/numpy.fft.fft.html), [`numpy.fft.fftshift`](https://numpy.org/doc/stable/reference/generated/numpy.fft.fftshift.html), [`numpy.fft.ifft`](https://numpy.org/doc/stable/reference/generated/numpy.fft.ifft.html), [`numpy.fft.ifftshift`](https://numpy.org/doc/stable/reference/generated/numpy.fft.ifftshift.html), [`scipy.fft`](https://docs.scipy.org/doc/scipy/reference/fft.html) <!--SR:!fsrs,2032-03-01T00:00:00.000Z,1923,1922.9461018,1,2,10,0,0,2026-11-25T00:00:00.000Z!2027-01-08,445,381-->
- discrete Fourier transform matrix ::@:: [`numpy.matmul`](https://numpy.org/doc/stable/reference/generated/numpy.matmul.html), [`numpy.meshgrid`](https://numpy.org/doc/stable/reference/generated/numpy.meshgrid.html) <!--SR:!fsrs,2032-03-22T00:00:00.000Z,1939,1939.28817485,1,2,10,0,0,2026-11-30T00:00:00.000Z!fsrs,2032-06-04T00:00:00.000Z,1996,1996.32986052,1,2,10,0,0,2026-12-17T00:00:00.000Z-->
- general ::@:: [`numpy.arange`](https://numpy.org/doc/stable/reference/generated/numpy.arange.html), [`numpy.cos`](https://numpy.org/doc/stable/reference/generated/numpy.cos.html), [`numpy.dot`](https://numpy.org/doc/stable/reference/generated/numpy.dot.html), [`numpy.linspace`](https://numpy.org/doc/stable/reference/generated/numpy.linspace.html) <!--SR:!fsrs,2030-09-18T00:00:00.000Z,1483,1483.18145805,1,2,9,0,0,2026-08-27T00:00:00.000Z!fsrs,2032-03-16T00:00:00.000Z,1935,1935.20445991,1,2,10,0,0,2026-11-28T00:00:00.000Z-->
- segmentation ::@:: [`numpy.array_split`](https://numpy.org/doc/stable/reference/generated/numpy.array_split.html), [`numpy.diff`](https://numpy.org/doc/stable/reference/generated/numpy.diff.html), [`numpy.split`](https://numpy.org/doc/stable/reference/generated/numpy.split.html), [`numpy.where`](https://numpy.org/doc/stable/reference/generated/numpy.where.html) <!--SR:!2027-01-01,439,381!2027-01-13,449,381-->
- signal ::@:: [`scipy.signal`](https://docs.scipy.org/doc/scipy/reference/signal.html), [`scipy.signal.get_window`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.signal.get_window.html), [`scipy.signal.resample`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.signal.resample.html) <!--SR:!2027-01-26,460,381!2026-12-27,435,381-->
- spectrum ::@:: [`numpy.absolute`](https://numpy.org/doc/stable/reference/generated/numpy.absolute.html), [`numpy.angle`](https://numpy.org/doc/stable/reference/generated/numpy.angle.html) <!--SR:!fsrs,2032-07-07T00:00:00.000Z,2022,2021.88227706,1,2,10,0,0,2026-12-24T00:00:00.000Z!fsrs,2032-03-27T00:00:00.000Z,1943,1943.3704559,1,2,10,0,0,2026-12-01T00:00:00.000Z-->
- statistics ::@:: [`numpy.std`](https://numpy.org/doc/stable/reference/generated/numpy.std.html) <!--SR:!fsrs,2032-01-29T00:00:00.000Z,1898,1898.39523509,1,2,10,0,0,2026-11-18T00:00:00.000Z!fsrs,2030-04-09T00:00:00.000Z,1227,1227.46701631,1,2,10,0,0,2026-11-29T00:00:00.000Z-->
- window ::@:: [`numpy.hamming`](https://numpy.org/doc/stable/reference/generated/numpy.hamming.html), [`scipy.signal.get_window`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.signal.get_window.html) <!--SR:!fsrs,2032-04-01T00:00:00.000Z,1947,1947.45162419,1,2,10,0,0,2026-12-02T00:00:00.000Z!fsrs,2032-07-08T00:00:00.000Z,2023,2023.32341083,1,2,10,0,0,2026-12-24T00:00:00.000Z-->

## Essentia

Essentia is {@{an open-source C++ library for audio analysis and audio-based music information retrieval}@}. It is best described as {@{a collection of low-level algorithms to _extract audio features_}@} that {@{you can freely combine by yourself to achieve high-level functions}@}. It is available from {@{<https://essentia.upf.edu/>}@}. <!--SR:!fsrs,2032-07-10T00:00:00.000Z,2025,2024.76229457,1,2,10,0,0,2026-12-24T00:00:00.000Z!fsrs,2032-02-19T00:00:00.000Z,1915,1914.76757605,1,2,10,0,0,2026-11-22T00:00:00.000Z!fsrs,2032-01-19T00:00:00.000Z,1890,1890.20135798,1,2,10,0,0,2026-11-16T00:00:00.000Z!fsrs,2032-07-05T00:00:00.000Z,2020,2020.43883495,1,2,10,0,0,2026-12-24T00:00:00.000Z-->

To use it, you will need to {@{follow the instructions to compile and install the library}@}. Then, the library {@{provides Python bindings}@} that allows you to {@{use algorithms in the library using Python directly instead of using C++}@}. <!--SR:!fsrs,2032-03-11T00:00:00.000Z,1931,1931.11962446,1,2,10,0,0,2026-11-27T00:00:00.000Z!fsrs,2032-01-24T00:00:00.000Z,1894,1894.29887739,1,2,10,0,0,2026-11-17T00:00:00.000Z!fsrs,2032-01-14T00:00:00.000Z,1886,1886.10251768,1,2,10,0,0,2026-11-15T00:00:00.000Z-->

## Freesound

Freesound provides {@{an application programming interface \(API\)}@} that allows you to {@{retrieve and edit data on Freesound}@}. Its API documentation is available on {@{<https://freesound.org/docs/api/>}@}. <!--SR:!fsrs,2032-02-03T00:00:00.000Z,1902,1902.49012434,1,2,10,0,0,2026-11-19T00:00:00.000Z!2027-01-23,458,381!fsrs,2032-07-14T00:00:00.000Z,2027,2027.38067588,1,2,10,0,0,2026-12-26T00:00:00.000Z-->

To use {@{the API}@}, you can {@{manually construct the request according to the API documentation}@}, or much more conveniently, use {@{an existing Python library that has already done all of this for you}@}, and you only need to {@{authenticate with an API key and call the correct functions}@}. <!--SR:!fsrs,2032-03-06T00:00:00.000Z,1927,1927.03350629,1,2,10,0,0,2026-11-26T00:00:00.000Z!fsrs,2032-02-29T00:00:00.000Z,1923,1922.9461018,1,2,10,0,0,2026-11-24T00:00:00.000Z!2026-12-31,438,381!fsrs,2032-07-16T00:00:00.000Z,2029,2028.81925912,1,2,10,0,0,2026-12-26T00:00:00.000Z-->
