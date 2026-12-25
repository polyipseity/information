---
aliases:
  - COMP 2611 MIPS
  - COMP 2611 Microprocessor without Interlocked Pipeline Stages
  - MIPS
  - Microprocessor without Interlocked Pipeline Stages
tags:
  - flashcard/active/special/academia/HKUST/COMP_2611/MIPS
  - language/in/English
---

# MIPS

- HKUST COMP 2611

## principles

This seems more like a pedagogical tool...

- good compromises ::@:: Instructions are 32 bits long, to make instruction fetching and decoding simpler. <!--SR:!fsrs,2030-12-13T00:00:00.000Z,1640,1640.45454967,1,2,9,0,0,2026-06-17T00:00:00.000Z!fsrs,2030-09-16T05:09:12.974Z,1564,1563.57150551,1,2,9,0,0,2026-06-05T05:09:12.974Z-->
- make common cases fast ::@:: Variants of instructions that accept _immediate_ operands instead of register or memory operands are available. <!--SR:!2029-12-16,1333,350!2029-06-27,1216,350-->
- simplicity favors regularity \(less cases\) ::@:: Each instruction is 32 bits long, and has a fixed number of operands. It makes CPU implementations simpler and allows better performance. <!--SR:!2029-07-14,1231,350!2029-01-12,1083,350-->
    - simplicity favors regularity / comparison ::@:: x86, a _complex_ instruction set computer \(CISC\) ISA, supports a variable number of operands. <!--SR:!2029-04-16,1161,350!2029-07-08,1226,350-->
- smaller is faster ::@:: Less registers means faster processors. More registers means more propagation delay \(longer travel time\). <!--SR:!2029-08-11,1254,350!2029-04-16,1160,350-->

## registers

Registers are {@{_fast_ temporary storage _inside_ the processor \(not on the main memory \(RAM\)\) used to hold _data_}@}. There is {@{a limited number}@} of registers. <!--SR:!2029-11-03,1307,350!2029-12-22,1339,350-->

Variables differ from registers in that {@{the former is a logical concept while the latter is a physical thing}@}. Thus, there can be {@{an unlimited number of variables}@}. <!--SR:!2029-04-09,1155,350!2029-04-12,1158,350-->

In MIPS, there are {@{32 registers}@}. They can be identified by {@{their names (depends on the _calling convention_) or their numbers \(from `$0` to `$31`\)}@}. They can hold {@{a _word_, which is 32 bits in size}@}. Commonly used registers include: {@{the readonly zero register `$zero` \(`$0`\), saved temporary registers `$s0`–`$s7` \(`$16`–`$23`\), \(non-saved\) temporary registers `$t0`–`$t7` \(`$8`–`$15`\), etc.}@} <!--SR:!2029-04-15,1159,350!2029-03-18,1137,350!2029-12-01,1318,350!2028-05-16,829,330-->

Almost always, {@{the number of variables in a program is much higher than the number of registers}@}. To {@{store those data}@}, {@{register values}@} are transferred {@{from and to the main memory \(via the CPU cache\), but with more propagation delay}@}. <!--SR:!2029-07-01,1220,350!2029-07-14,1230,350!2028-05-17,830,330!fsrs,2028-09-30T00:00:00.000Z,777,777.35406123,1,2,8,0,0,2026-08-15T00:00:00.000Z-->

The number of registers is {@{a balancing act: it should not be too few or too many}@}. If there are too few, {@{the potentially many variables}@} need to be frequently {@{transferred from and to the main memory \(RAM\), leading to performance loss}@}. If there are too many, processors are {@{more complicated, have higher clock cycle time}@}, which also leads to {@{performance loss}@}. <!--SR:!2029-11-10,1313,350!2029-08-10,1254,350!2029-10-04,1297,350!fsrs,2029-02-03T00:00:00.000Z,856,856.24087686,1,2,8,0,0,2026-10-01T00:00:00.000Z!fsrs,2029-02-12T00:00:00.000Z,864,863.92454151,1,2,8,0,0,2026-10-02T00:00:00.000Z-->

\(__this course__: Note that when doing questions, {@{do not assume registers have a specific value, e.g. 0, unless otherwise specified}@}. That is, you need to {@{initialize its value}@}.\) <!--SR:!fsrs,2032-08-29T00:00:00.000Z,2126,2125.84414965,1,2,10,0,0,2026-11-03T00:00:00.000Z!fsrs,2033-02-16T00:00:00.000Z,2262,2262.21980759,1,2,10,0,0,2026-12-08T00:00:00.000Z-->

## memory

The main memory is usually {@{a physical RAM}@}. It can {@{store much data, much more than the registers}@}. <!--SR:!2029-07-15,1232,350!2027-12-05,755,330-->

In MIPS, {@{the main memory cannot be manipulated directly}@}. Instead, {@{values need to be transferred from _registers_ to the main memory, and vice versa}@}. <!--SR:!2029-08-07,1251,350!2029-12-20,1337,350-->

We can treat the main memory as {@{a _contagious_ storage locations}@}. Each storage location {@{stores a byte, which has a size of 8 bits}@}. The storage location are addressed by {@{indices starting from 0}@}. Usually, addresses are {@{written in hexadecimal}@}. <!--SR:!2029-06-22,1212,350!2029-08-19,1261,350!2029-08-09,1253,350!2029-06-16,1207,350-->

In MIPS, to address a memory location, we need {@{a base address and an offset}@}. The base address is {@{provided by a register, while the offset is provided by a constant}@}. The actual address is {@{simply the sum of the base address and the offset}@}. Often, the base address is {@{the starting address of an array}@}, while the offset is {@{an array index _multiplied_ by the array element size \(in higher level programming languages, e.g. C, this multiplication is done for you\)}@}. {@{The _memory operand_ syntax}@} is {@{`offset($base)`, e.g. `-4($s0)`}@}. <!--SR:!2029-08-15,1258,350!2029-08-17,1259,350!2029-06-20,1210,350!2029-04-15,1160,350!2029-09-10,1277,350!2029-09-23,1288,350!2029-08-12,1255,350-->

### endianness

When {@{addressing multiple bytes}@}, it is important to {@{take note of _endianness_: _big endian_ and _little endian_}@}. {@{A _big-endian_ system}@} stores {@{the most significant byte of a word at the smallest memory address and the least significant byte \(word _end_\) at the largest}@}. {@{A _little-endian_ system}@} stores {@{the least-significant byte \(word _end_\) at the smallest address}@}. It also describes {@{the order of byte transmission over a digital link}@}. Using a familiar example, when {@{you write numbers, you start with the most significant digit and end with the least significant digit from left to right}@}. This is {@{analogous to _big endian_}@}. <!--SR:!2029-09-15,1282,350!2029-07-03,1221,350!2029-12-25,1342,350!2028-02-17,815,330!2029-07-12,1229,350!2029-07-06,1224,350!2029-08-16,1258,350!fsrs,2031-01-16T00:00:00.000Z,1650,1650.20759525,1,2,9,0,0,2026-07-11T00:00:00.000Z!fsrs,2033-01-06T00:00:00.000Z,2230,2230.24019752,1,2,10,0,0,2026-11-29T00:00:00.000Z-->

For {@{assembly instructions that store multi-byte data}@}, it uses {@{the endianness of the underlying machine}@}, so that you {@{do not need to worry about endianness when defining data}@}. <!--SR:!fsrs,2031-12-26T00:00:00.000Z,1943,1943.3704559,1,2,10,0,0,2026-08-31T00:00:00.000Z!fsrs,2031-11-25T00:00:00.000Z,1923,1922.9461018,1,2,10,0,0,2026-08-20T00:00:00.000Z!fsrs,2027-01-29T00:00:00.000Z,140,140.44399864,1,2,2,0,0,2026-09-11T00:00:00.000Z-->

Note that it does not make sense to {@{talk about the endianness of a register, as they have no memory addresses}@}. When transferring multiple bytes from and to the main memory, big-endian systems {@{stores them in the main memory in big-endian, transfers them to registers by interpreting them in big-endian, and receives them from registers by writing them in big-endian}@}, and {@{vice versa for little-endian}@}. In both cases, {@{the data transfer instructions are agnostic of the endianness, i.e. does not need to care about the endianness}@}. <!--SR:!fsrs,2031-01-02T00:00:00.000Z,1656,1656.35686083,1,2,10,0,0,2026-06-21T00:00:00.000Z!fsrs,2030-12-18T00:00:00.000Z,1644,1644.43224944,1,2,9,0,0,2026-06-18T00:00:00.000Z!fsrs,2030-09-24T05:07:31.665Z,1572,1572.3176042,1,2,9,0,0,2026-06-05T05:07:31.665Z!2030-08-26,1569,375-->

## instructions

Each instruction is written as {@{`ins op_1, op_2, ..., op_n`, where `ins` is the instruction and `op_i` are its operands}@}. Each line {@{contain at most one instruction}@}. Comments {@{start with `#` and end with a newline}@}. <!--SR:!2029-12-09,1326,350!2029-11-04,1308,350!2028-03-04,818,330-->

Below, the accompanying code to the right is {@{a piece of pseudo C code showing its semantics}@}. For placeholders: <!--SR:!fsrs,2030-10-02T05:07:27.904Z,1580,1579.63312619,1,2,9,0,0,2026-06-05T05:07:27.904Z-->

- `$s`, `$t`, and `$d` \(in order of instruction encoding\) ::@:: It can be any 32-bit named/numbered register \(5 bits to encode\). <!--SR:!fsrs,2030-11-17T14:16:20.129Z,1619,1619.11630335,1,2,9,0,0,2026-06-12T14:16:20.129Z!fsrs,2030-10-13T05:09:01.172Z,1591,1590.86906995,1,2,9,0,0,2026-06-05T05:09:01.172Z-->
- `imm` ::@:: It can be any 16-bit constant, which may be unextended, sign-extended, or zero-extended depending on the instruction. <!--SR:!2030-09-22,1590,375!2030-10-04,1601,375-->
- `offset` ::@:: It can be any 16-bit signed constant. It can represent a signed 16-bit byte offset, or an address or label representable by a signed 16-bit 4-byte offset \(effectively 18 bits\) from the current instruction. <!--SR:!2029-03-03,1125,355!fsrs,2031-01-02T00:00:00.000Z,1656,1656.35686083,1,2,10,0,0,2026-06-21T00:00:00.000Z-->
- `target` ::@:: It can be any 26-bit unsigned constant. It can represent an address or label that has its upper 4 bits same as the current instruction \(the lower 28 bits can be different, and the lower 2 bits must be 0\). <!--SR:!fsrs,2030-09-30T05:08:55.960Z,1578,1578.17620593,1,2,9,0,0,2026-06-05T05:08:55.960Z!fsrs,2030-12-23T00:00:00.000Z,1648,1648.40853155,1,2,9,0,0,2026-06-19T00:00:00.000Z-->
- `PC` ::@:: It is the 32-bit address of the current instruction \(program counter\). <!--SR:!fsrs,2030-10-25T08:13:42.682Z,1601,1600.60130072,1,2,9,0,0,2026-06-07T08:13:42.682Z!fsrs,2030-09-25T01:08:58.181Z,1572,1571.78143325,1,2,9,0,0,2026-06-06T01:08:58.181Z-->
    - `nPC` ::@:: It is a _concept_ \(_not_ a real register\) containing the 32-bit address of the _next_ instruction \(next program counter\), i.e. `PC+4`. <!--SR:!fsrs,2033-01-01T00:00:00.000Z,2226,2226.23807926,1,2,10,0,0,2026-11-28T00:00:00.000Z!fsrs,2033-03-09T00:00:00.000Z,2274,2274.19527604,1,2,10,0,0,2026-12-17T00:00:00.000Z-->
- `h` ::@:: It can be any 5-bit unsigned constant. It is used for bit-shit instructions. <!--SR:!fsrs,2030-12-18T00:00:00.000Z,1644,1644.43224944,1,2,9,0,0,2026-06-18T00:00:00.000Z!fsrs,2030-11-14T14:16:20.606Z,1616,1616.2494261,1,2,9,0,0,2026-06-12T14:16:20.606Z-->

Common instruction variants include {@{immediate `_i`, unsigned `_u` \(`_i` comes before `_u`\)}@}. The former {@{indicates that the instruction takes an 16-bit immediate operand in place of a register operand}@}. The latter {@{indicates that the instruction interprets the operands as unsigned integers, and additionally does not _trap_ on _overflow_}@}. Note that {@{signed integers in MIPS are always encoded using two's complement}@}. <!--SR:!fsrs,2031-01-02T00:00:00.000Z,1656,1656.35686083,1,2,10,0,0,2026-06-21T00:00:00.000Z!fsrs,2030-09-30T08:13:27.857Z,1576,1575.71518216,1,2,9,0,0,2026-06-07T08:13:27.857Z!fsrs,2030-12-08T02:44:25.370Z,1636,1636.47556058,1,2,9,0,0,2026-06-16T02:44:25.370Z!fsrs,2032-01-01T00:00:00.000Z,1956,1955.61016068,1,2,10,0,0,2026-08-24T00:00:00.000Z-->

One would notice that {@{some reasonable instructions are missing}@}. This is an example of {@{good design compromise}@} between {@{expressiveness and too many instructions reducing performance of all instructions}@}. <!--SR:!2029-07-17,1233,350!fsrs,2027-11-01T00:00:00.000Z,411,410.53158835,3.24197837,2,8,0,0,2026-09-16T00:00:00.000Z!fsrs,2029-09-25T00:00:00.000Z,1011,1011.29835701,1,2,7,0,0,2026-12-19T00:00:00.000Z-->

### program counter

{@{The program counter \(PC\) or instruction address register}@} contains {@{the 32-bit address of the current instruction}@}. {@{The _concept_ \(_not_ a real register\) next program counter \(nPC\)}@} contains {@{the next instruction to be executed}@}. Every time {@{an instruction is executed}@}, {@{the PC is updated to the nPC, and nPC is usually added 4 \(next instruction\)}@}. Note that some instruction {@{causes nPC to be added by an offset \(e.g. relative jump instructions\) or causes nPC to be set to a register \(e.g. semi-absolute jump instructions\)}@}. {@{The `goto` in the pseudo C code below}@} is {@{meant to indicate this}@}, but is {@{slightly different from that in C, as explained in the next sentence}@}. Note that in these cases, {@{the PC is still updated to the nPC before updating the nPC}@}, e.g. {@{the next instruction in memory after a jump instruction is still executed}@}. This is why {@{_branch delay slots_ \(mentioned below\) are added after jump instructions}@}. This also explains why {@{the "and link" instructions \(i.e. `jal`, `bgezal`, `bltzal`\) and PC-relative addressing mode is based on nPC or `PC+4`}@}. <!--SR:!fsrs,2032-06-29T00:00:00.000Z,2077,2077.41341492,1,2,10,0,0,2026-10-22T00:00:00.000Z!fsrs,2033-01-27T00:00:00.000Z,2246,2246.2381643,1,2,10,0,0,2026-12-04T00:00:00.000Z!2027-01-17,524,401!2027-01-09,514,401!2026-12-31,507,401!fsrs,2032-10-26T00:00:00.000Z,2170,2170.09977723,1,2,10,0,0,2026-11-17T00:00:00.000Z!fsrs,2032-08-17T00:00:00.000Z,2116,2116.34865879,1,2,10,0,0,2026-11-01T00:00:00.000Z!fsrs,2032-08-04T00:00:00.000Z,2106,2105.68415047,1,2,10,0,0,2026-10-29T00:00:00.000Z!fsrs,2032-06-19T00:00:00.000Z,2069,2069.32583277,1,2,10,0,0,2026-10-20T00:00:00.000Z!2027-01-10,519,401!2027-02-06,537,401!fsrs,2032-10-03T00:00:00.000Z,2154,2154.0218629,1,2,10,0,0,2026-11-10T00:00:00.000Z!fsrs,2032-07-25T00:00:00.000Z,2098,2097.61236858,1,2,10,0,0,2026-10-27T00:00:00.000Z!2027-07-01,651,412-->

\(__this course__: For this course, {@{you do not need to know _branch delay slots_}@}. That is, you write in {@{MIPS without branch delay slots, which MARS simulate by default}@}. But you do need to know that {@{if there is a branch, the PC will need be _flushed_}@}, which allures to that {@{nPC instead of PC is updated by branching instructions}@}.\) <!--SR:!2027-01-16,520,401!fsrs,2032-09-23T00:00:00.000Z,2146,2145.97655349,1,2,10,0,0,2026-11-08T00:00:00.000Z!2027-01-11,480,392!2028-08-10,874,445-->

The program counter {@{cannot be read or written directly}@}. However, it can be indirectly read {@{using `jal`, where the PC of the `jal` instruction _plus 8_ \(for MARS and this course, use _plus 4_\) is saved to `$ra`}@}. It is indirectly written {@{by executing instructions, or branching and jump instructions}@}. <!--SR:!fsrs,2032-10-01T00:00:00.000Z,2150,2149.99976191,1,2,10,0,0,2026-11-12T00:00:00.000Z!fsrs,2032-09-18T00:00:00.000Z,2142,2141.95223489,1,2,10,0,0,2026-11-07T00:00:00.000Z!fsrs,2032-09-03T00:00:00.000Z,2130,2129.87276382,1,2,10,0,0,2026-11-04T00:00:00.000Z-->

### operands

There are {@{3 types of operands}@} \(at least in this course\) in MIPS: {@{immediate \(constant\) operand, memory operand, and register operand}@}. Note that the first one is {@{limited to 16 bits \(see instruction encoding\)}@}, and {@{for _arithmetic_ operations \(e.g. excludes _bitwise_ operations), is always _sign-extended_}@}. <!--SR:!fsrs,2030-12-23T00:00:00.000Z,1648,1648.40853155,1,2,9,0,0,2026-06-19T00:00:00.000Z!fsrs,2030-10-05T05:09:57.334Z,1583,1582.53817916,1,2,9,0,0,2026-06-05T05:09:57.334Z!2030-08-20,1563,375!fsrs,2030-09-30T08:13:41.730Z,1576,1575.71518216,1,2,9,0,0,2026-06-07T08:13:41.730Z-->

In terms of {@{execution time}@}, {@{immediate \(constant\) operands}@} are {@{the fastest as they are encoded in the instruction}@}. {@{Register operands}@} are {@{still fast since registers are inside to the processor}@}. {@{Memory operands}@} are {@{extremely slow comparatively since they are very far comparatively from the processor}@}. This is why {@{there are multiple variants of the same operation, but with one accepting immediate operands}@}. <!--SR:!2029-12-07,1324,350!2029-11-09,1313,350!2029-08-13,1256,350!2029-09-11,1278,350!2029-07-23,1238,350!2029-04-04,1151,350!2029-06-07,1200,350!2029-04-10,1156,350-->

Note that while {@{`$zero` or `$0`}@} has {@{the semantics of _constant_ zero}@}, it is {@{_not_ a constant operand but a register operand}@}. So {@{it can only be used in locations where a register operand is expected}@}. <!--SR:!2029-12-03,1320,350!2029-08-21,1263,350!2029-08-14,1257,350!2029-04-17,1162,350-->

### arithmetic instructions

- add ::@:: `add $d, $s, $t`: `$d = $s + $t;`, signed, traps on overflow <!--SR:!fsrs,2030-12-08T02:44:07.181Z,1636,1636.47556058,1,2,9,0,0,2026-06-16T02:44:07.181Z!fsrs,2030-09-23T05:04:32.425Z,1571,1570.84524539,1,2,9,0,0,2026-06-05T05:04:32.425Z-->
- add immediate ::@:: `addi $t, $s, imm`: `$t = $s + imm;`, signed, traps on overflow; `imm` is sign-extended <!--SR:!fsrs,2030-09-18T05:09:02.480Z,1566,1566.40930025,1,2,9,0,0,2026-06-05T05:09:02.480Z!fsrs,2031-01-02T00:00:00.000Z,1656,1656.35686083,1,2,10,0,0,2026-06-21T00:00:00.000Z-->
- add immediate unsigned ::@:: `addiu $t, $s, imm`: `$t = $s + imm;`, unsigned, does not trap on overflow; `imm` is sign-extended \(_surprise_!\) <!--SR:!fsrs,2030-10-06T05:07:18.930Z,1584,1583.98624549,1,2,9,0,0,2026-06-05T05:07:18.930Z!fsrs,2030-09-27T05:07:38.967Z,1575,1575.25310397,1,2,9,0,0,2026-06-05T05:07:38.967Z-->
    - add immediate unsigned / note ::@:: Recall that in two's complement, at a bit level, addition is the same as that for unsigned integers. Thus, for two's complement, `addiu` can be used in place of `addi` to avoid trapping on overflow. <!--SR:!fsrs,2030-10-06T05:09:11.910Z,1584,1583.98624549,1,2,9,0,0,2026-06-05T05:09:11.910Z!2030-08-30,1572,375-->
- add unsigned ::@:: `addu $d, $s, $t`: `$d = $s + $t;`, unsigned, does not trap on overflow <!--SR:!fsrs,2030-09-23T05:06:37.622Z,1571,1570.84524539,1,2,9,0,0,2026-06-05T05:06:37.622Z!fsrs,2030-12-13T00:00:00.000Z,1640,1640.45454967,1,2,9,0,0,2026-06-17T00:00:00.000Z-->
    - add unsigned / note ::@:: Recall that in two's complement, at a bit level, addition is the same as that for unsigned integers. Thus, for two's complement, `addu` can be used in place of `add` to avoid trapping on overflow. <!--SR:!2027-09-23,697,335!2028-09-16,986,355-->
- divide ::@:: `div $s, $t`: `$LO = $s / $t; $HI = $s % $t;`, signed; `$LO` \(quotient\) is rounded towards zero, while `$HI` \(remainder\) is such that `$s == $t * $LO + $HI` <!--SR:!2030-08-10,1553,375!fsrs,2030-11-28T11:08:25.469Z,1629,1628.51329569,1,2,9,0,0,2026-06-13T11:08:25.469Z-->
- divide immediate ::@:: `divi` does not exist. <!--SR:!fsrs,2031-01-02T00:00:00.000Z,1656,1656.35686083,1,2,10,0,0,2026-06-21T00:00:00.000Z!fsrs,2030-11-19T14:16:26.480Z,1621,1620.54541606,1,2,9,0,0,2026-06-12T14:16:26.480Z-->
- divide immediate unsigned ::@:: `diviu` does not exist. <!--SR:!fsrs,2031-01-02T00:00:00.000Z,1656,1656.35686083,1,2,10,0,0,2026-06-21T00:00:00.000Z!fsrs,2030-12-13T00:00:00.000Z,1640,1640.45454967,1,2,9,0,0,2026-06-17T00:00:00.000Z-->
- divide unsigned ::@:: `divu $s, $t`: `$LO = $s / $t; $HI = $s % $t;`, unsigned; `$LO` \(quotient\) is rounded towards zero <!--SR:!fsrs,2030-11-29T13:39:52.604Z,1629,1628.51329569,1,2,9,0,0,2026-06-14T13:39:52.604Z!2030-08-09,1552,375-->
    - divide unsigned / note ::@:: Unlike addition and subtraction, two's complement signed division and unsigned division are not equivalent. <!--SR:!fsrs,2030-10-02T05:04:31.758Z,1580,1579.63312619,1,2,9,0,0,2026-06-05T05:04:31.758Z!2030-09-19,1587,375-->
- multiply \(lower 32 bits\) ::@:: `mul $d, $s, $t`: `$d = $s * $t`, signed, lower 32 bits; `$LO` and `$HI` may or may not be cobbled \(MARS cobbles them\); for this course, treat it as a _pseudo-instruction_ \(even though it is not\) <!-- <https://stackoverflow.com/a/52748907> --> <!--SR:!2028-12-03,1057,372!2028-09-14,933,352-->
- multiply unsigned \(lower 32 bits\) ::@:: `mulu` does not exist. <!--SR:!fsrs,2031-10-02T00:00:00.000Z,1886,1886.10251768,1,2,10,0,0,2026-08-03T00:00:00.000Z!fsrs,2031-12-05T00:00:00.000Z,1935,1935.20445991,1,2,10,0,0,2026-08-18T00:00:00.000Z-->
- multiply ::@:: `mult $s, $t`: `$HI:$LO = $s * $t;`, signed ; note the register placeholder `$d` is unused <!--SR:!fsrs,2030-11-17T14:16:26.866Z,1619,1619.11630335,1,2,9,0,0,2026-06-12T14:16:26.866Z!2030-08-23,1565,375-->
    - multiply / overflow ::@:: Overflow is not possible if you consider `$HI:$LO` together. \(__this course__: No overflow occurs if every bit of `$HI` equals the sign bit of `$LO`.\) <!--SR:!2027-01-17,521,401!fsrs,2030-12-05T08:13:39.875Z,1642,1641.84464192,1,2,9,0,0,2026-06-07T08:13:39.875Z-->
- multiply immediate ::@:: `multi` does not exist. <!--SR:!fsrs,2030-10-12T05:07:16.805Z,1590,1589.74927005,1,2,9,0,0,2026-06-05T05:07:16.805Z!fsrs,2030-09-25T01:08:59.570Z,1572,1571.78143325,1,2,9,0,0,2026-06-06T01:08:59.570Z-->
- multiply immediate unsigned ::@:: `multiu` does not exist. <!--SR:!2030-08-27,1569,375!2030-08-30,1572,375-->
- multiply unsigned ::@:: `multu $s, $t`: `$HI:$LO = $s * $t;`, unsigned; note the register placeholder `$d` is unused <!--SR:!fsrs,2030-10-05T05:07:11.422Z,1583,1582.53817916,1,2,9,0,0,2026-06-05T05:07:11.422Z!fsrs,2030-09-23T05:07:19.927Z,1571,1570.84524539,1,2,9,0,0,2026-06-05T05:07:19.927Z-->
    - multiply unsigned / note ::@:: Unlike addition and subtraction, two's complement signed division and unsigned division are not equivalent. <!--SR:!2028-06-26,919,350!2030-05-13,1473,370-->
    - multiply unsigned / overflow ::@:: Overflow is not possible if you consider `$HI:$LO` together. \(__this course__: No overflow occurs if every bit of `$HI` is 0.\) <!--SR:!fsrs,2033-02-12T00:00:00.000Z,2254,2254.23087863,1,2,10,0,0,2026-12-12T00:00:00.000Z!2027-01-24,524,401-->
- subtract ::@:: `sub $d, $s, $t`: `$d = $s - $t;`, signed, traps on overflow <!--SR:!fsrs,2030-12-13T00:00:00.000Z,1640,1640.45454967,1,2,9,0,0,2026-06-17T00:00:00.000Z!fsrs,2030-10-01T05:08:35.796Z,1579,1579.25091907,1,2,9,0,0,2026-06-05T05:08:35.796Z-->
- subtract immediate ::@:: `subi` does not exist. Use `addi` with a negative constant instead. <!--SR:!fsrs,2030-11-16T14:16:27.831Z,1618,1617.68424759,1,2,9,0,0,2026-06-12T14:16:27.831Z!fsrs,2031-01-02T00:00:00.000Z,1656,1656.35686083,1,2,10,0,0,2026-06-21T00:00:00.000Z-->
- subtract immediate unsigned ::@:: `subiu` does not exist. Use `addiu` with a negative constant instead. <!--SR:!2030-09-17,1585,375!fsrs,2030-09-20T05:08:34.891Z,1568,1567.89119273,1,2,9,0,0,2026-06-05T05:08:34.891Z-->
- subtract unsigned ::@:: `subu $d, $s, $t`: `$d = $s - $t;`, unsigned, does not trap on overflow <!--SR:!fsrs,2030-09-16T05:09:03.880Z,1564,1563.57150551,1,2,9,0,0,2026-06-05T05:09:03.880Z!2030-08-11,1554,375-->
    - subtract unsigned / note ::@:: Recall that in two's complement, at a bit level, subtraction is the same as that for unsigned integers. Thus, for two's complement, `subu` can be used in place of `sub` to avoid trapping on overflow. <!--SR:!2030-05-02,1462,370!2030-08-24,1566,375-->

### bitwise instructions

- bitwise and ::@:: `and $d, $s, $t`: `$d = $s & $t;` <!--SR:!fsrs,2030-11-16T14:16:23.203Z,1618,1617.68424759,1,2,9,0,0,2026-06-12T14:16:23.203Z!fsrs,2030-09-18T05:08:59.493Z,1566,1566.40930025,1,2,9,0,0,2026-06-05T05:08:59.493Z-->
- bitwise and immediate ::@:: `andi $t, $s, imm`: `$t = $s & imm;`; `imm` is zero-extended <!--SR:!2030-05-12,1472,370!fsrs,2030-10-25T14:16:19.566Z,1596,1596.4440758,1,2,9,0,0,2026-06-12T14:16:19.566Z-->
- bitwise exclusive or ::@:: `xor $d, $s, $t`: `$d = $s ^ $t;` <!--SR:!2030-07-11,1523,370!fsrs,2030-09-30T08:13:40.838Z,1576,1575.71518216,1,2,9,0,0,2026-06-07T08:13:40.838Z-->
- bitwise exclusive or immediate ::@:: `xori $t, $s, imm`: `$t = $s ^ imm;`; `imm` is zero-extended <!--SR:!2030-09-04,1572,370!2030-08-17,1560,375-->
- bitwise nor ::@:: `nor $d, $s, $t`: `$d = ~($s | $t);` <!--SR:!2030-08-24,1567,375!fsrs,2030-11-23T14:16:26.066Z,1625,1624.53001068,1,2,9,0,0,2026-06-12T14:16:26.066Z-->
- bitwise nor immediate ::@:: `nori` does not exist. Unfortunately, it cannot be replaced by a single instruction. It can be replaced by `ori` and then a `nor` with `$0`. <!--SR:!fsrs,2030-10-11T05:07:26.787Z,1589,1589.42706439,1,2,9,0,0,2026-06-05T05:07:26.787Z!fsrs,2030-09-05T05:07:24.658Z,1553,1553.49720846,1,2,9,0,0,2026-06-05T05:07:24.658Z-->
- bitwise or ::@:: `or $d, $s, $t`: `$d = $s | $t;` <!--SR:!2030-08-21,1563,375!fsrs,2030-12-13T00:00:00.000Z,1640,1640.45454967,1,2,9,0,0,2026-06-17T00:00:00.000Z-->
- bitwise or immediate ::@:: `ori $t, $s, imm`: `$t = $s | imm;`; `imm` is zero-extended <!--SR:!fsrs,2030-09-25T01:08:58.910Z,1572,1571.78143325,1,2,9,0,0,2026-06-06T01:08:58.910Z!2030-08-22,1564,375-->
- shift left arithmetic ::@:: `sla` does not exist. It would have been equivalent to `sll`. <!--SR:!2030-07-06,1525,375!fsrs,2030-11-29T13:39:51.187Z,1629,1628.51329569,1,2,9,0,0,2026-06-14T13:39:51.187Z-->
- shift left logical ::@:: `sll $d, $t, h`: `$d = $t << h;`, padded by 0 <!--SR:!fsrs,2030-12-03T06:05:59.957Z,1632,1632.49514412,1,2,9,0,0,2026-06-15T06:05:59.957Z!2028-09-24,994,355-->
    - shift left logical / arithmetic ::@:: Assuming _no overflow_, it has the same effect as multiplying a _signed_/_unsigned_ integer by 2<sup>_h_</sup>. <!--SR:!2027-01-10,515,401!fsrs,2033-03-19T00:00:00.000Z,2282,2282.17391221,1,2,10,0,0,2026-12-19T00:00:00.000Z-->
- shift left logical variable ::@:: `sllv $d, $t, $s`: `$d = $t << $s;`, padded by 0; if `$s >= 32`, MIPS IV does not define it, while MIPS32 takes the lower 5 bits <!--SR:!fsrs,2030-11-19T14:16:32.126Z,1621,1620.54541606,1,2,9,0,0,2026-06-12T14:16:32.126Z!2028-04-04,780,335-->
- shift right arithmetic ::@:: `sra $d, $t, h`: `$d = $t >> h;`, sign-extended <!--SR:!2030-03-11,1418,370!2030-03-12,1419,370-->
    - shift right arithmetic / arithmetic ::@:: It has the same effect as floor dividing \(i.e. rounded towards negative infinity\) a _signed_ integer by 2<sup>_h_</sup>. Overflow is impossible. <!--SR:!2030-03-13,1420,401!fsrs,2033-01-12T00:00:00.000Z,2234,2234.24126267,1,2,10,0,0,2026-12-01T00:00:00.000Z-->
- shift right arithmetic variable ::@:: `srav $d, $t, $s`: `$d = $t >> $s;`, sign-extended; if `$s >= 32`, MIPS IV does not define it, while MIPS32 takes the lower 5 bits <!--SR:!fsrs,2031-10-31T00:00:00.000Z,1907,1906.58386004,1,2,10,0,0,2026-08-11T00:00:00.000Z!2027-08-05,673,352-->
- shift right logical ::@:: `srl $d, $t, h`: `$d = $t >> h;`, padded by 0 <!--SR:!fsrs,2030-09-16T05:09:46.970Z,1564,1563.57150551,1,2,9,0,0,2026-06-05T05:09:46.970Z!fsrs,2030-09-17T05:07:14.880Z,1565,1564.99928455,1,2,9,0,0,2026-06-05T05:07:14.880Z-->
    - shift right logical / arithmetic ::@:: It has the same effect as floor dividing \(i.e. rounded towards negative infinity\) an _unsigned_ integer by 2<sup>_h_</sup>. Overflow is impossible. <!--SR:!2026-12-29,509,401!fsrs,2032-09-26T00:00:00.000Z,2146,2145.97655349,1,2,10,0,0,2026-11-11T00:00:00.000Z-->
- shift right logical variable ::@:: `srlv $d, $t, $s`: `$d = $t >> $s;`, padded by 0; if `$s >= 32`, MIPS IV does not define it, while MIPS32 takes the lower 5 bits <!--SR:!2030-07-18,1530,370!2028-06-15,923,355-->

### data instructions

- load byte ::@:: `lb $t, offset($s)`: `$t = *((*int8_t) &MEM[$s + offset]);`; the loaded 8 bits are sign-extended <!--SR:!fsrs,2030-09-24T05:08:58.211Z,1572,1572.3176042,1,2,9,0,0,2026-06-05T05:08:58.211Z!2028-08-16,955,355-->
- load byte unsigned ::@:: `lbu $t, offset($s)`: `$t = *((*uint8_t) &MEM[$s + offset]);`; the loaded 8 bits are zero-extended <!--SR:!2029-04-13,1159,355!fsrs,2030-09-05T05:09:10.911Z,1553,1553.49720846,1,2,9,0,0,2026-06-05T05:09:10.911Z-->
- load upper immediate ::2:: `lui $t, imm`: `$t = imm << 16;`; `imm` is unextended; note the lower 16 bits are 0s
- load halfword ::@:: `lh $t, offset($s)`: `$t = *((*int16_t) &MEM[$s + offset]);`; the loaded 16 bits are sign-extended <!--SR:!2028-12-19,1066,355!2030-08-11,1554,375-->
- load halfword unsigned ::@:: `lhu $t, offset($s)`: `$t = *((*uint16_t) &MEM[$s + offset]);`; the loaded 16 bits are zero-extended <!--SR:!2028-09-04,974,350!fsrs,2030-09-23T05:08:32.481Z,1571,1570.84524539,1,2,9,0,0,2026-06-05T05:08:32.481Z-->
- load word ::@:: `lw $t, offset($s)`: `$t = *((*uint32_t) (&MEM[$s + offset]));` <!--SR:!fsrs,2030-11-23T14:16:28.312Z,1625,1624.53001068,1,2,9,0,0,2026-06-12T14:16:28.312Z!2030-08-07,1550,375-->
- move from HI ::@:: `mfhi $d`: `$d = $HI;`; note the register placeholder is `$d` instead of `$s` <!--SR:!2030-08-29,1571,375!fsrs,2030-11-13T14:16:28.787Z,1615,1614.81188325,1,2,9,0,0,2026-06-12T14:16:28.787Z-->
- move from LO ::2:: `mflo $d`: `$d = $LO;`; note the register placeholder is `$d` instead of `$s`
- store byte ::@:: `sb $t, offset($s)`: `*((*uint8_t) (&MEM[$s + offset])) = 0xff & $t;` <!--SR:!2028-09-04,974,350!2028-09-08,978,350-->
- store halfword ::@:: `sh $t, offset($s)`: `*((*uint16_t) (&MEM[$s + offset])) = 0xffff & $t;` <!--SR:!fsrs,2030-09-24T05:09:56.211Z,1572,1572.3176042,1,2,9,0,0,2026-06-05T05:09:56.211Z!fsrs,2030-10-27T14:16:32.596Z,1598,1597.86722871,1,2,9,0,0,2026-06-12T14:16:32.596Z-->
- store word ::@:: `sw $t, offset($s)`: `*((*uint32_t) (&MEM[$s + offset])) = $t;` <!--SR:!2028-06-21,915,350!2029-02-11,1110,355-->

### jump instructions

- branch on equal ::@:: `beq $s, $t, offset`: `if ($s == $t) { goto nPC + offset << 2; }` <!--SR:!2030-07-29,1541,375!fsrs,2030-12-23T00:00:00.000Z,1648,1648.40853155,1,2,9,0,0,2026-06-19T00:00:00.000Z-->
- branch on greater than or equal to zero ::@:: `bgez $s, offset`: `if ($s >= 0) { goto nPC + offset << 2; }` <!--SR:!fsrs,2030-09-18T05:07:21.865Z,1566,1566.40930025,1,2,9,0,0,2026-06-05T05:07:21.865Z!2028-08-30,969,355-->
- branch on greater than or equal to zero and link ::@:: `bgezal $s, offset`: `if ($s >= 0) { $ra = nPC + 4; goto nPC + offset << 2; }` \(`nPC+4` instead of nPC is due to a branch delay slot; for MARS and this course, ignore this and treat it as the next instruction: nPC\) <!--SR:!2029-05-13,1154,350!fsrs,2030-09-23T05:07:30.669Z,1571,1570.84524539,1,2,9,0,0,2026-06-05T05:07:30.669Z-->
- branch on greater than zero ::@:: `bgtz $s, offset`: `if ($s > 0) { goto nPC + offset << 2; }` <!--SR:!2028-08-12,951,350!2029-01-14,1086,355-->
- branch on greater than zero and link ::@:: `bgtzal` does not exist. For uncertain reasons \(maybe because ≥ and < only requires reading the sign bit\), only `bgezal` \(≥\) and `bltzal` \(<\) exist. <!--SR:!fsrs,2030-10-10T05:07:16.000Z,1588,1588.31281981,1,2,9,0,0,2026-06-05T05:07:16.000Z!2029-03-04,1126,355-->
- branch on less than or equal to zero ::@:: `blez $s, offset`: `if ($s <= 0) { goto nPC + offset << 2; }` <!--SR:!fsrs,2030-10-22T14:16:22.196Z,1593,1592.51833538,1,2,9,0,0,2026-06-12T14:16:22.196Z!2030-04-12,1450,370-->
- branch on less than or equal to zero and link ::@:: `blezal` does not exist. For uncertain reasons \(maybe because ≥ and < only requires reading the sign bit\), only `bgezal` \(≥\) and `bltzal` \(<\) exist. <!--SR:!2029-01-05,1060,355!fsrs,2030-12-18T00:00:00.000Z,1644,1644.43224944,1,2,9,0,0,2026-06-18T00:00:00.000Z-->
- branch on less than zero ::@:: `bltz $s, offset`: `if ($s < 0) { goto nPC + offset << 2; }` <!--SR:!fsrs,2030-09-27T05:07:37.541Z,1575,1574.84419039,1,2,9,0,0,2026-06-05T05:07:37.541Z!2027-08-02,644,335-->
- branch on less than zero and link ::@:: `bltzal $s, offset`: `if ($s < 0) { goto offset $ra = nPC + 4; goto nPC + offset << 2; }` \(`nPC+4` instead of nPC is due to a branch delay slot; for MARS and this course, ignore this and treat it as the next instruction: nPC\) <!--SR:!fsrs,2030-11-13T14:16:33.152Z,1615,1614.81188325,1,2,9,0,0,2026-06-12T14:16:33.152Z!2027-03-26,554,350-->
- branch on not equal ::@:: `bne $s, $t, offset`: `if ($s != $t) { goto nPC + offset << 2; }` <!--SR:!2030-08-27,1564,370!2030-07-16,1528,370-->
- jump ::@:: `j target`: `goto (nPC & 0xf0000000) | (target << 2);` <!--SR:!fsrs,2030-11-29T13:39:46.544Z,1629,1628.51329569,1,2,9,0,0,2026-06-14T13:39:46.544Z!2028-08-27,966,355-->
- jump and link ::@:: `jal target`: `$ra = nPC + 4; goto (nPC & 0xf0000000) | (target << 2);` \(`nPC+4` instead of nPC is due to a branch delay slot; for MARS and this course, ignore this and treat it as the next instruction: nPC\) <!--SR:!2030-08-17,1560,375!2030-08-25,1567,375-->
- jump register ::@:: `jr $s`: `goto $s;` <!--SR:!fsrs,2030-10-14T05:07:29.157Z,1592,1592.30809802,1,2,9,0,0,2026-06-05T05:07:29.157Z!2030-08-19,1562,375-->

### comparison instructions

- set on less than ::@:: `slt $d, $s, $t`: `$d = $s < $t;`, signed <!--SR:!2028-09-01,971,355!fsrs,2030-11-19T14:16:25.147Z,1621,1620.54541606,1,2,9,0,0,2026-06-12T14:16:25.147Z-->
- set on less than immediate ::@:: `slti $t, $s, imm`: `$t = $s < imm;`, signed; `imm` is sign-extended <!--SR:!2030-09-21,1589,375!2030-08-28,1570,375-->
- set on less than immediate unsigned ::@:: `sltiu $t, $s, imm`: `$t = $s < imm;`, unsigned; `imm` is sign-extended \(_surprise_!\) <!--SR:!fsrs,2031-03-03T00:00:00.000Z,1585,1585.47596738,1,2,10,0,0,2026-10-30T00:00:00.000Z!2030-09-18,1586,375-->
- set on less than unsigned ::@:: `sltu $d, $s, $t`: `$d = $s < $t;`, unsigned <!--SR:!fsrs,2030-10-19T14:16:27.552Z,1590,1589.66330278,1,2,9,0,0,2026-06-12T14:16:27.552Z!2030-07-26,1538,370-->

## floating-point instructions

Note that the floating-point register operands must be {@{even numbered for double instructions}@}. <!--SR:!2027-11-01,704,424-->

- absolute double ::@:: `abs.d $fd, $fs`: `$fd = abs($fs);` <!--SR:!2027-10-09,689,424!fsrs,2029-12-28T00:00:00.000Z,1166,1166.42668263,1,2,10,0,0,2026-10-19T00:00:00.000Z-->
- absolute single ::@:: `abs.s $fd, $fs`: `$fd = abs($fs);` <!--SR:!2027-12-06,735,424!2027-10-23,701,424-->
- add double ::@:: `add.d $fd, $fs, $ft`: `$fd = $fs + $ft;` <!--SR:!2027-10-12,691,424!2027-10-02,682,424-->
- add single ::@:: `add.s $fd, $fs, $ft`: `$fd = $fs + $ft;` <!--SR:!2027-10-18,696,424!2027-11-03,710,424-->
- branch on false ::@:: `bc1f target`: `if (!$FLAG) { goto (nPC & 0xf0000000) | (target << 2); }` <!--SR:!2027-12-08,736,424!2027-04-21,514,404-->
- branch on true ::@:: `bc1t target`: `if ($FLAG) { goto (nPC & 0xf0000000) | (target << 2); }` <!--SR:!fsrs,2030-04-10T00:00:00.000Z,1238,1238.04611067,1,2,10,0,0,2026-11-19T00:00:00.000Z!2027-05-14,531,404-->
- compare equal to double ::@:: `c.eq.d $fs, $ft`: `$FLAG = $fs == $ft;` <!--SR:!2027-10-16,695,424!2027-10-09,688,424-->
- compare equal to single ::@:: `c.eq.s $fs, $ft`: `$FLAG = $fs == $ft;` <!--SR:!2027-11-06,712,424!2027-10-27,704,424-->
- compare greater than double ::@:: `c.gt.d $fs, $ft`: `$FLAG = $fs > $ft;` <!--SR:!2027-10-06,686,424!2027-10-25,702,424-->
- compare greater than single ::@:: `c.gt.s $fs, $ft`: `$FLAG = $fs > $ft;` <!--SR:!2027-11-04,711,424!2027-10-17,696,424-->
- compare greater than or equal to double ::@:: `c.ge.d $fs, $ft`: `$FLAG = $fs >= $ft;` <!--SR:!2027-10-22,700,424!2027-10-04,685,424-->
- compare greater than or equal to single ::@:: `c.ge.s $fs, $ft`: `$FLAG = $fs >= $ft;` <!--SR:!2027-10-08,688,424!2027-10-07,687,424-->
- compare less than double ::@:: `c.lt.d $fs, $ft`: `$FLAG = $fs < $ft;` <!--SR:!fsrs,2029-05-26T11:08:23.490Z,1078,1077.96861472,1,2,9,0,0,2026-06-13T11:08:23.490Z!2027-10-19,697,424-->
- compare less than single ::@:: `c.lt.s $fs, $ft`: `$FLAG = $fs < $ft;` <!--SR:!2027-09-21,672,424!2027-10-16,696,424-->
- compare less than or equal to double ::@:: `c.le.d $fs, $ft`: `$FLAG = $fs <= $ft;` <!--SR:!2027-11-28,728,424!2027-09-30,681,424-->
- compare less than or equal to single ::@:: `c.le.s $fs, $ft`: `$FLAG = $fs <= $ft;` <!--SR:!2027-10-10,690,424!2027-11-14,716,424-->
- compare not equal to double ::@:: `c.neq.d $fs, $ft`: `$FLAG = $fs != $ft;` <!--SR:!2027-12-21,747,424!2027-12-05,734,424-->
- compare not equal to single ::@:: `c.neq.s $fs, $ft`: `$FLAG = $fs != $ft;` <!--SR:!2027-10-03,683,424!2027-09-22,673,424-->
- divide double ::@:: `div.d $fd, $fs, $ft`: `$fd = $fs / $ft;` <!--SR:!2027-11-03,706,424!2027-10-22,700,424-->
- divide single ::@:: `div.s $fd, $fs, $ft`: `$fd = $fs / $ft;` <!--SR:!2027-10-10,689,424!2027-11-02,709,424-->
- load double coprocessor 1 ::@:: `ldc1 $ft, offset($s)`: `$ft = *((*float64_t) (&MEM[$s + offset]));` <!--SR:!2027-09-27,678,424!2027-10-31,707,424-->
- load word coprocessor 1 ::@:: `lwc1 $ft, offset($s)`: `$ft = *((*float32_t) (&MEM[$s + offset]));` <!--SR:!2027-10-30,707,424!fsrs,2030-08-23T00:00:00.000Z,1486,1485.95975269,1,2,9,0,0,2026-07-29T00:00:00.000Z-->
- multiply double ::@:: `mul.d $fd, $fs, $ft`: `$fd = $fs * $ft;` <!--SR:!2027-10-26,703,424!2027-11-15,717,424-->
- multiply single ::@:: `mul.s $fd, $fs, $ft`: `$fd = $fs * $ft;` <!--SR:!2027-11-01,708,424!2027-11-16,717,424-->
- negate double ::@:: `neg.d $fd, $fs`: `$fd = -$fs;` <!--SR:!2027-11-11,717,424!2027-12-04,733,424-->
- negate single ::@:: `neg.s $fd, $fs`: `$fd = -$fs;` <!--SR:!2027-10-20,698,424!2027-10-29,706,424-->
- store double coprocessor 1 ::@:: `sdc1 $ft, offset($s)`: `*((*float64_t) (&MEM[$s + offset])) = $ft;` <!--SR:!2027-03-25,492,404!fsrs,2030-03-04T08:13:38.607Z,1366,1366.38858908,1,2,9,0,0,2026-06-07T08:13:38.607Z-->
- store word coprocessor 1 ::@:: `swc1 $ft, offset($s)`: `*((*float32_t) (&MEM[$s + offset])) = $ft;` <!--SR:!2027-05-19,535,404!2027-12-09,737,424-->
- subtract double ::@:: `sub.d $fd, $fs, $ft`: `$fd = $fs - $ft;` <!--SR:!2027-12-15,742,424!2027-10-24,701,424-->
- subtract single ::@:: `sub.s $fd, $fs, $ft`: `$fd = $fs - $ft;` <!--SR:!2027-09-26,677,424!2027-11-12,718,424-->

### miscellaneous instructions

- no operation ::@:: `noop`: does nothing; encoded by all 0s, which represents `sll $0, $0, 0` \(in fact, _almost all_ instruction that has `$0` as its destination register does nothing\) <!--SR:!2030-07-17,1529,370!fsrs,2030-11-19T14:16:27.229Z,1621,1620.54541606,1,2,9,0,0,2026-06-12T14:16:27.229Z-->
- syscall ::@:: `syscall`: generates a software interrupt <!--SR:!2029-01-31,1099,355!2030-03-12,1419,370-->

### encoding

All instructions are {@{4 bytes \(32 bits\) long}@}. This is an example of {@{the _regularity_ principle}@}. There are {@{3 formats: R format \(for R instructions\), I format \(for I instructions\), and J format \(for J instructions)}@}. Multiple formats {@{increases hardware complexity, but the formats are kept similar to try to reduce this}@}. Below, the format fields {@{start from higher bits to lower bits}@}. <!--SR:!fsrs,2030-11-17T14:16:30.840Z,1619,1619.11630335,1,2,9,0,0,2026-06-12T14:16:30.840Z!2030-09-27,1595,375!2030-08-27,1570,375!2030-08-12,1555,375!2030-08-18,1561,375-->

- R format ::@:: all operands are registers \(ignoring the "immediate" operand in bit-shift instructions\) without offsets <p> opcode: 6 bits → rs: 5 bits → rt: 5 bits → rd: 5 bits → shift \(shamt\): 5 bits → funct: 6 bits <!--SR:!2030-09-20,1588,375!2030-08-08,1551,375-->
- I format ::@:: one operand is immediate \(the "immediate" operand in bit-shift instructions is not really immediate\) or an offset is present <p> opcode: 6 bits → rs: 5 bits → rt: 5 bits → imm: 16 bits <!--SR:!2030-04-19,1457,370!2030-08-21,1564,375-->
- J format ::@:: the only operand is an pseudo-address <p> opcode: 6 bits → pseudo-address: 26 bits <!--SR:!fsrs,2030-11-13T14:16:24.418Z,1615,1614.81188325,1,2,9,0,0,2026-06-12T14:16:24.418Z!2030-08-23,1566,375-->

The format fields include {@{opcode, rs, rt, rd, shift \(shamt\), funct, imm, and pseudo-address}@}. They mean: <!--SR:!fsrs,2030-12-28T00:00:00.000Z,1652,1652.38340052,1,2,9,0,0,2026-06-20T00:00:00.000Z-->

- opcode ::@:: 6 bits; opcode of the instruction <p> - R format: this is almost always 0, since the funct field is used instead <!--SR:!fsrs,2030-11-24T11:08:27.742Z,1625,1624.53001068,1,2,9,0,0,2026-06-13T11:08:27.742Z!2030-08-05,1548,375-->
- rs ::@:: 5 bits <p> - R format: first source register operand <br/> - I format: source or memory register operand <!--SR:!2028-09-29,999,355!fsrs,2030-09-30T05:07:23.652Z,1578,1577.78509629,1,2,9,0,0,2026-06-05T05:07:23.652Z-->
- rt ::@:: 5 bits <p> - R format: second source register operand <br/> - I format: destination or non-memory register operand <!--SR:!fsrs,2030-10-25T14:16:30.233Z,1596,1596.4440758,1,2,9,0,0,2026-06-12T14:16:30.233Z!fsrs,2030-11-16T14:16:25.651Z,1618,1617.68424759,1,2,9,0,0,2026-06-12T14:16:25.651Z-->
- rd ::@:: 5 bits <p> - R format: destination register operand <!--SR:!2030-07-28,1540,370!fsrs,2030-09-17T05:06:38.847Z,1565,1564.99928455,1,2,9,0,0,2026-06-05T05:06:38.847Z-->
- shift \(shamt\) ::@:: 5 bits <p> - R format: number of bits to shift, ranging from 0 to 31 \(i.e. unsigned\), and should almost always be 0 for non-bit-shift instructions <!--SR:!fsrs,2030-09-25T01:09:00.670Z,1572,1571.78143325,1,2,9,0,0,2026-06-06T01:09:00.670Z!2027-08-06,658,335-->
- funct ::@:: 6 bits <p> - R format: opcode of the instruction, and is almost always used instead of the opcode field <!--SR:!fsrs,2030-09-01T05:07:22.893Z,1549,1549.13546323,1,2,9,0,0,2026-06-05T05:07:22.893Z!2030-05-01,1461,370-->
- imm ::@:: 16 bits <p> - I format: a 16-bit immediate constant that may be unextended, sign-extended, or zero-extended depending on the instruction, a signed 16-bit offset, or an address or label representable by a signed 16-bit 4-byte offset \(effectively 18 bits\) from the current instruction <!--SR:!2028-08-29,968,355!fsrs,2030-09-26T05:07:13.216Z,1574,1573.78685775,1,2,9,0,0,2026-06-05T05:07:13.216Z-->
- pseudo-address ::@:: 26 bits <p> - J format: a 26-bit unsigned constant, representing an address or label that has its upper 4 bits same as the current instruction \(the lower 28 bits can be different, and the lower 2 bits must be 0\) <!--SR:!2027-03-30,505,315!fsrs,2030-12-28T00:00:00.000Z,1652,1652.38340052,1,2,9,0,0,2026-06-20T00:00:00.000Z-->

{@{The register fields}@} are encoded by {@{the named registers' corresponding number name}@}. <!--SR:!2030-03-13,1420,370!fsrs,2027-01-29T00:00:00.000Z,140,140.44399864,1,2,2,0,0,2026-09-11T00:00:00.000Z-->

For {@{bit-shift instructions}@}, note that {@{unlike other instructions, for variable bit-shift instructions, `$s` \(the rs field\) is on the right hand side instead of the left hand side, and `$t` \(the rt field\) is on the left hand side instead of the right hand side}@}. Also, {@{for "immediate" bit-shift instructions, `$s` \(the rs field\) is unused}@}. For {@{instructions taking a single register operand only}@}, {@{`$s` is usually used}@}, and {@{`$d` \(R format\) or `$t` \(I format\) is used if the register is to be written \(e.g. `lui`, `mfhi`, `mflo`\)}@}. For {@{instructions without operands \(e.g. `syscall`\)}@}, they are {@{in R format}@}. <!--SR:!2029-07-31,1259,372!2030-02-27,1406,372!fsrs,2031-10-29T00:00:00.000Z,1907,1906.58386004,1,2,10,0,0,2026-08-09T00:00:00.000Z!fsrs,2029-10-28T00:00:00.000Z,1185,1185.04276085,1,2,10,0,0,2026-07-31T00:00:00.000Z!fsrs,2031-12-27T00:00:00.000Z,1952,1951.53152462,1,2,10,0,0,2026-08-23T00:00:00.000Z!2027-07-03,653,412!2027-07-02,652,412!fsrs,2027-01-29T00:00:00.000Z,140,140.44399864,1,2,2,0,0,2026-09-11T00:00:00.000Z-->

Notice that {@{some fields are unused}@}. Sometimes, they can be {@{any value \(and we would not care\), but sometimes not}@}, so it is {@{best to always set unused fields to all 0s \(unless otherwise specified\)}@}. <!--SR:!fsrs,2030-09-30T05:07:20.688Z,1578,1578.17620593,1,2,9,0,0,2026-06-05T05:07:20.688Z!2028-03-28,794,335!fsrs,2031-08-30T00:00:00.000Z,1861,1861.48228544,1,2,10,0,0,2026-07-26T00:00:00.000Z-->

## calling conventions

There are {@{two _major_ calling conventions}@} for MIPS: {@{O32, N32/N64}@}. We will {@{use O32}@} for this course. <!--SR:!2029-07-30,1245,350!2029-06-13,1204,350!2029-07-02,1221,350-->

Also take note of {@{callee-saved \(preserved on call\) and caller-saved registers}@}. This is explained in [§ procedures](#procedures) below. <!--SR:!2027-01-13,518,401-->

### O32 calling convention

The 32 registers are used as follows:

| Name            | Number      | Use                                                                       | Callee must preserve?                                                                                                   |
|:---------------:| ----------- | ------------------------------------------------------------------------- |:-----------------------------------------------------------------------------------------------------------------------:|
| __`$zero`__     | `$0`        | constant 0                                                                | —                                                                                                                       |
| __`$at`__       | `$1`        | assembler temporary                                                       | <div style="background: #FFC7C7; color: black; vertical-align: middle; text-align: center;">No</div>                    |
| __`$v0`–`$v1`__ | `$2`–`$3`   | values for function returns and expression evaluation                     | <div style="background: #FFC7C7; color: black; vertical-align: middle; text-align: center;">No</div>                    |
| __`$a0`–`$a3`__ | `$4`–`$7`   | function arguments                                                        | <div style="background: #FFC7C7; color: black; vertical-align: middle; text-align: center;">No</div>                    |
| __`$t0`–`$t7`__ | `$8`–`$15`  | temporaries                                                               | <div style="background: #FFC7C7; color: black; vertical-align: middle; text-align: center;">No</div>                    |
| __`$s0`–`$s7`__ | `$16`–`$23` | saved temporaries                                                         | <div style="background: #9EFF9E; color: black; vertical-align: middle; text-align: center;">Yes</div>                   |
| __`$t8`–`$t9`__ | `$24`–`$25` | temporaries                                                               | <div style="background: #FFC7C7; color: black; vertical-align: middle; text-align: center;">No</div>                    |
| __`$k0`–`$k1`__ | `$26`–`$27` | reserved for OS kernel                                                    | —                                                                                                                       |
| __`$gp`__       | `$28`       | global pointer                                                            | <div style="background: #9EFF9E; color: black; vertical-align: middle; text-align: center;">Yes (except PIC code)</div> |
| __`$sp`__       | `$29`       | [stack pointer](../../../../general/stack-based%20memory%20allocation.md) | <div style="background: #9EFF9E; color: black; vertical-align: middle; text-align: center;">Yes</div>                   |
| __`$fp`__       | `$30`       | [frame pointer](../../../../general/frame%20pointer.md#FRAME-POINTER)     | <div style="background: #9EFF9E; color: black; vertical-align: middle; text-align: center;">Yes</div>                   |
| __`$ra`__       | `$31`       | [return address](../../../../general/return%20statement.md)               | —                                                                                                                       |

> __flashcards__
>
> - register blocks ::@:: `$zero` <br/> `$at` <br/> `$v0`–`$v1` \(2\) <br/> `$a0`–`$a3` \(4\) <br/> `$t0`–`$t7` \(8\) <br/> `$s0`–`$s7` \(8\) <br/> `$t8`–`$t9` \(2\) <br/> `$k0`–`$k1` \(2\) <br/> `$gp` <br/> `$sp` <br/> `$fp` <br/> `$ra` <!--SR:!2027-11-09,605,270!fsrs,2029-05-26T00:00:00.000Z,942,941.84809643,3.99122837,2,10,0,0,2026-10-27T00:00:00.000Z-->
>     - register blocks / semantics ::@:: zero → asm temp → expr eval & fun ret ×2 → fun arg ×4 → temp ×8 → saved temp ×8 → temp ×2 → kernel ×2 → global ptr → stack ptr → frame \(base\) ptr → return addr <!--SR:!2028-05-05,852,330!2029-09-19,1286,350-->
> - __`$zero`__ ::@:: `$0`: constant 0 <!--SR:!2029-12-02,1319,350!2029-11-07,1310,350-->
> - __`$at`__ ::@:: `$1`: assembler temporary <!--SR:!2029-09-30,1294,350!2029-08-20,1262,350-->
> - __`$v0`–`$v1`__ ::@:: `$2`–`$3`: values for function returns and expression evaluation <!--SR:!2028-11-13,950,330!2029-08-11,1254,350-->
> - __`$a0`–`$a3`__ ::@:: `$4`–`$7`: function arguments <!--SR:!2029-08-10,1254,350!2029-12-26,1343,350-->
> - __`$t0`–`$t7`__ ::@:: `$8`–`$15`: temporaries <!--SR:!2029-01-24,1093,350!2029-06-12,1203,350-->
> - __`$s0`–`$s7`__ ::@:: `$16`–`$23`: saved temporaries <!--SR:!2029-10-08,1300,350!2029-07-31,1245,350-->
> - __`$t8`–`$t9`__ ::@:: `$24`–`$25`: temporaries <!--SR:!2029-07-04,1223,350!2029-12-10,1327,350-->
> - __`$k0`–`$k1`__ ::@:: `$26`–`$27`: reserved for OS kernel <!--SR:!2028-01-01,776,330!2028-08-07,890,330-->
> - __`$gp`__ ::@:: `$28`: global pointer <!--SR:!2029-04-20,1164,350!2029-09-24,1289,350-->
> - __`$sp`__ ::@:: `$29`: [stack pointer](../../../../general/stack-based%20memory%20allocation.md) <!--SR:!2027-12-07,756,330!2029-07-18,1234,350-->
> - __`$fp`__ ::@:: `$30`: [frame pointer](../../../../general/frame%20pointer.md#FRAME-POINTER) <!--SR:!2029-09-13,1280,350!2029-12-23,1340,350-->
> - __`$ra`__ ::@:: `$31`: [return address](../../../../general/return%20statement.md) <!--SR:!2029-03-09,1129,350!2029-12-24,1341,350-->
> - callee-saved register blocks ::@:: saved temp, global ptr \(except PIC code\), stack ptr, frame \(base\) ptr <p> \(__this course__: additionally, return addr\) <!--SR:!2029-08-09,1253,350!2027-03-17,534,310-->
> - caller-saved register blocks ::@:: asm temp, expr eval & fun ret, fun arg, temp <!--SR:!2029-11-01,1305,350!2027-05-07,543,310-->

The caller places {@{procedure arguments in `$a0`–`$a3` \(4 registers\)}@} \(if you have more arguments, {@{they will need to be passed in the stack}@}\). Then it {@{invokes `jal` to jump to the procedure \(callee\)}@}. The callee saves {@{`$ra` to the stack using the pseudo-instruction `push`}@}. Then it {@{executes}@}. Then it places {@{the return value in `$v0`–`$v1` \(2 registers\) \(the 2 registers are usually used together to hold a 64-bit value\)}@}. Then it {@{pops the stack to `$ra` using the pseudo-instruction `pop`, and returns to the caller by `jr $ra`}@}. <!--SR:!fsrs,2033-02-28T00:00:00.000Z,2270,2270.20442073,1,2,10,0,0,2026-12-12T00:00:00.000Z!fsrs,2032-11-25T00:00:00.000Z,2194,2194.18434604,1,2,10,0,0,2026-11-23T00:00:00.000Z!2027-02-02,533,401!fsrs,2032-11-17T00:00:00.000Z,2186,2186.16037489,1,2,10,0,0,2026-11-23T00:00:00.000Z!2027-01-11,520,401!fsrs,2032-11-02T00:00:00.000Z,2178,2178.13207453,1,2,10,0,0,2026-11-16T00:00:00.000Z!fsrs,2032-08-30T00:00:00.000Z,2126,2125.84414965,1,2,10,0,0,2026-11-04T00:00:00.000Z-->

If {@{you have more than 4 arguments}@}, then you {@{pass the extra arguments \(i.e. arguments after the 4th argument\), _pushing_ from _right to left_ \(so that the stack top points to the 1st extra argument\)}@}. Then, the callee {@{_pops_ the extra arguments from the stack and uses them}@}, so {@{the caller does not need to pop the extra arguments from the stack itself}@}. <!--SR:!2027-02-04,535,401!fsrs,2033-02-22T00:00:00.000Z,2262,2262.21980759,1,2,10,0,0,2026-12-14T00:00:00.000Z!fsrs,2032-09-13T00:00:00.000Z,2138,2137.92680333,1,2,10,0,0,2026-11-06T00:00:00.000Z!fsrs,2032-09-14T00:00:00.000Z,2138,2137.92680333,1,2,10,0,0,2026-11-07T00:00:00.000Z-->

## assembly

{@{The assembler}@} is {@{responsible for translating human-readable assembly to machine-readable machine code}@}. That means we need to {@{learn how to write the human-readable assembly file}@}. <!--SR:!2029-12-28,1345,350!2029-09-29,1293,350!2029-07-03,1222,350-->

### assembly format

Comments {@{start with `#` and end with a newline}@}. {@{Labels}@} are {@{like "bookmarks" of the program}@}, so that {@{you can reference the "bookmark" from other assembly lines by its name}@}. Its syntax is {@{`(label name): (code)`}@}. To {@{load the address of a label into a register}@}, use {@{the _pseudo-instruction_ `la $reg, (label name)` \(load address\)}@}. To {@{specify a location to jump to in an instruction}@}, {@{simply use the label name}@}. <!--SR:!2029-03-25,1143,350!2029-03-07,1128,350!2029-06-13,1205,350!2029-11-14,1316,350!2029-07-04,1222,350!2029-09-18,1285,350!2029-04-22,1166,350!2029-04-19,1163,350!2029-06-05,1198,350-->

In a program, you usually have {@{2 segments: `.data` and `.text`}@}. To begin such a segment, {@{simply start it with the segment header `.(segment name)` in its own line}@}. Then, {@{all text after this line and before the next segment header}@} belongs to that segment. In {@{the `.data` segment}@}, you {@{put data inside}@}. You can {@{modify the data while executing the program using the instruction `sw`}@}. In {@{the `.text` segment}@}, you {@{put runnable code inside \(the name "text" is quite un-descriptive, but this is historical convention...\)}@}. <!--SR:!2029-06-24,1214,350!2029-11-12,1315,350!2029-11-18,1320,350!2029-10-12,1304,350!2029-06-18,1209,350!2029-01-30,1098,350!2029-03-06,1126,350!2029-03-23,1141,350-->

In the `.data` segment, {@{data are stored into the memory _contagiously_ in declaration order}@}. The first byte of data {@{may have an arbitrary memory address, called _offset_}@}, and {@{later bytes are stored contagiously \(sometimes with small padding between different data for _alignment_\) after the first byte}@}. <!--SR:!2029-06-21,1211,350!2029-11-02,1306,350!2029-12-08,1325,350-->

{@{The above "instructions" starting with a period `.`}@} are {@{more properly called _assembler directives_}@}. They include directives that {@{specify alignment, data, strings, symbol visibility, etc.}@} They are {@{not actual MIPS instructions}@} since {@{they are processed by the assembler during assembly rather than run during program execution}@}. <!--SR:!2029-04-23,1167,350!2029-12-14,1331,350!2029-06-23,1213,350!2029-12-12,1329,350!2029-04-03,1150,350-->

### assembly directives

- `.align <n>` ::@:: _Align_ the _next_ datum on a 2<sup>_n_</sup>-byte boundary. That is, the next datum starts at an address that is a multiple of 2<sup>_n_</sup>. <p> If _n_ is 0, automatic _alignment_ is turned off, since 2<sup>0</sup> = 1, which is effectively no alignment. <!--SR:!2029-08-01,1246,350!2029-03-08,1129,350-->
- `.ascii <str>` ::@:: Stores a non-null-terminated \(ASCII\) string. <!--SR:!2029-12-11,1328,350!2029-07-16,1232,350-->
- `.asciiz <str>` ::@:: Stores a null-terminated \(ASCII\) string. <!--SR:!2029-07-29,1244,350!2029-09-16,1283,350-->
- `.byte <b1>, ..., <bn>` ::@:: Stores the specified _n_ bytes \(8 bits\). <!--SR:!2028-10-05,934,330!2029-12-15,1332,350-->
- `.data` ::@:: Starts the data segment. <!--SR:!2029-02-07,1101,350!2029-02-18,1112,350-->
- `.double <d1>, ..., <dn>` ::@:: Stores the specified _n_ doubles \(64 bits, 8 bytes\). <!--SR:!2029-03-01,1123,350!2029-12-10,1327,350-->
- `.float <f1>, ..., <fn>` ::@:: Stores the specified _n_ floats \(32 bits, 4 bytes\). <!--SR:!2029-09-12,1279,350!2029-12-12,1329,350-->
- `.globl <sym>` ::@:: \(The name is _not_ a typo!\) Declare the symbol `<sym>` is global. The symbol is not removed from the resulting object/program file. That is, other assembly files can reference it. This is also required for the entry point label, so that the OS knows where to start the program. <!--SR:!2029-02-08,1102,350!2029-12-13,1330,350-->
- `.half <h1>, ..., <hn>` ::@:: Stores the specified _n_ half-words \(16 bits, 2 bytes\). <!--SR:!2029-06-12,1204,350!2029-07-19,1235,350-->
- `.space <num>` ::@:: Reserves the specified number of _bytes_. This can be used to define global but uninitialized variables. <!--SR:!fsrs,2033-04-20T00:00:00.000Z,2309,2308.64058775,1,2,10,0,0,2026-12-24T00:00:00.000Z!fsrs,2033-01-06T00:00:00.000Z,2226,2226.23807926,1,2,10,0,0,2026-12-03T00:00:00.000Z-->
- `.text [<addr>]` ::@:: Starts the code \(text\) segment, starting at the \(optional\) address `<addr>`. <!--SR:!2028-03-02,815,330!2029-08-02,1247,350-->
- `.word <w1>, ..., <wn>` ::@:: Stores the specified _n_ words \(32 bits, 4 bytes\). <!--SR:!2029-12-27,1344,350!2029-08-10,1254,350-->

### entry point

The convention is {@{the entry point \(first instruction to be executed when a program starts\) is labeled by the label `.__start`}@}. Additionally, {@{the label needs to be global, specified using `.globl __start`}@}. For example, a way to start a program is: <p> {@{<pre>.text<br/>.globl \_\_start<br/>\_\_start:<br/># your instructions here</pre>}@}. <!--SR:!2029-02-09,1103,350!2029-04-23,1167,350!2029-07-13,1230,350-->

## control flow

In {@{higher level programming languages}@}, we have {@{`do-while`, `if`, `for`, `while`, etc. for control flow}@}. In MIPS, we have {@{`beq` (branch if equal), `bne` (branch if not equal), and `j` (jump) for control flow}@}. These, {@{coupled with comparison instructions \(introduced below\)}@}, can {@{support implementing all conventional control flow structures in higher level programming languages}@}, and additionally {@{allows for unconventional \(less readable\) control flow}@}. <!--SR:!2029-07-22,1237,350!2029-09-17,1284,350!2029-08-18,1260,350!2027-11-25,746,330!2029-04-21,1165,350!2029-06-17,1208,350-->

To convert {@{structured control flow statements into assembly}@} manually, {@{identify _basic blocks_}@}, which is {@{a sequence of consecutive code that has no branching _to_ and _from_ other code}@}. Then, {@{a control flow graph}@} can be {@{constructed out of these basic blocks}@}. Finally, _label_ {@{the basic blocks at their beginnings}@} and add {@{conditional and/or unconditional jumps at their endings}@} to {@{model the control flow graph}@}. \(__this course__: Include {@{the beginning label and the ending conditional and/or unconditional jumps}@} in a basic block.\) {@{A compiler}@} {@{essentially does the same thing automatically}@}, and {@{with additional optimizations \(e.g. reordering\) for performance and/or code size}@}. Also, during program execution, {@{an advanced processor}@} may {@{identify instructions that form basic blocks and accelerate them}@}. <!--SR:!2029-12-13,1330,350!2029-03-24,1142,350!2029-12-05,1322,350!2028-01-24,795,330!2029-09-25,1290,350!2029-11-13,1315,350!2029-01-11,1082,350!2029-07-05,1223,350!2029-06-19,1209,350!2029-12-21,1338,350!2029-01-18,1087,350!2028-09-13,853,447!2028-08-18,831,447!2028-09-12,852,447-->

To convert {@{an `if...else if...else` statement}@}, a common pattern is {@{a bunch of comparison and conditional jumps}@} to {@{the basic blocks}@}, then {@{the basic blocks each ending}@} with {@{a jump to the exit label}@}, and finally {@{the exit label at the end}@}. To convert {@{an `while` statement}@}, a common pattern is {@{a loop label}@}, then {@{comparison and conditional jump to the exit label}@}, {@{the code}@}, and finally {@{a jump to the loop label}@}. You can {@{extrapolate the rest}@} for yourself. You may also {@{simplify the code}@}. <!--SR:!2029-10-05,1298,350!2028-03-03,817,330!2029-07-28,1243,350!2029-07-15,1231,350!fsrs,2028-10-06T00:00:00.000Z,842,842.40213709,1,2,8,0,0,2026-06-17T00:00:00.000Z!fsrs,2028-09-25T06:05:58.765Z,833,833.15731558,1,2,8,0,0,2026-06-15T06:05:58.765Z!fsrs,2028-10-06T00:00:00.000Z,842,842.40213709,1,2,8,0,0,2026-06-17T00:00:00.000Z!fsrs,2028-09-14T11:08:26.470Z,824,823.89693925,1,2,8,0,0,2026-06-13T11:08:26.470Z!fsrs,2028-10-12T00:00:00.000Z,847,847.01881638,1,2,8,0,0,2026-06-18T00:00:00.000Z!fsrs,2028-09-14T11:08:24.449Z,824,823.89693925,1,2,8,0,0,2026-06-13T11:08:24.449Z!fsrs,2028-10-01T02:44:26.389Z,838,837.78167149,1,2,8,0,0,2026-06-16T02:44:26.389Z!fsrs,2028-10-01T02:44:09.005Z,838,837.78167149,1,2,8,0,0,2026-06-16T02:44:09.005Z!fsrs,2028-09-25T06:05:57.188Z,833,833.15731558,1,2,8,0,0,2026-06-15T06:05:57.188Z-->

## pseudo-instructions

Since {@{MIPS have few instructions}@}, some common code {@{requires multiple instructions}@}. Pseudo-instructions are {@{_assembler macros_ that help replace these multiple instructions with a single line}@}. Since {@{these instructions are not real}@}, they are {@{replaced by multiple instructions implementing the pseudo-instruction during assembly}@}, and thus {@{does not appear in the resulting program file}@}. Note that this also means {@{the set of pseudo-instructions available is not standardized and may vary across different assemblers}@}. That means {@{some pseudo-instructions below may not be usable in your assembler}@}. It also means {@{different assemblers may use different implementations \(in particular, different from that given below\) to replace the same pseudo-instruction}@}. <!--SR:!fsrs,2030-10-03T05:07:12.348Z,1581,1580.71365749,1,2,9,0,0,2026-06-05T05:07:12.348Z!fsrs,2030-10-19T14:16:23.914Z,1590,1589.66330278,1,2,9,0,0,2026-06-12T14:16:23.914Z!2030-08-22,1565,375!2030-08-02,1544,370!2030-08-16,1559,375!2030-09-03,1571,370!2027-01-11,516,401!2027-01-14,523,401!2027-07-04,654,412-->

The benefit of pseudo-instructions is that {@{they simplify your code to make it more understandable}@}. The _only_ cost is that {@{a register, `$at`, is reserved for use to replace pseudo-instructions with real instructions by the assembler}@}. \({@{Requiring multiple instructions is _not_ a cost}@} since {@{with or without pseudo-instructions, you still need multiple instructions unless the architecture makes it a real instruction}@}.\) <!--SR:!2027-02-05,536,401!fsrs,2032-07-15T00:00:00.000Z,2090,2089.53617638,1,2,10,0,0,2026-10-25T00:00:00.000Z!2027-01-02,513,401!2027-01-25,525,401-->

- absolute ::@:: `abs $d, $s`: `$d = abs($s)`; implemented by `addu $d, $zero, $s; bgez $d, 2; (branch delay slot); sub $d, $zero, $s;` \(use 1 instead of 2 for MIPS without branch delay slots, which MARS simulate by default\) <!--SR:!2028-11-06,946,361!fsrs,2031-04-25T00:00:00.000Z,1742,1741.8011585,1,2,10,0,0,2026-07-18T00:00:00.000Z-->
- branch on equal to zero ::@:: `beqz $s, offset`: `if ($s == 0) { goto nPC + offset << 2; }`; implemented by `beq $s, $zero, offset;` <!--SR:!2028-02-16,789,436!2028-03-23,809,436-->
- branch on greater than ::@:: `bgt $s, $t, offset`: `if ($s > $t) { goto nPC + offset << 2; }`; implemented by `slt $at, $t, $s; bne $at, $zero, offset;` <!--SR:!fsrs,2030-09-24T00:00:00.000Z,1401,1400.74671421,1,2,10,0,0,2026-11-23T00:00:00.000Z!fsrs,2032-09-08T00:00:00.000Z,2134,2133.90042994,1,2,10,0,0,2026-11-05T00:00:00.000Z-->
- branch on greater than or equal to ::@:: `bge $s, $t, offset`: `if ($s >= $t) { goto nPC + offset << 2; }`; implemented by `slt $at, $s, $t; beq $at, $zero, offset;` <!--SR:!fsrs,2029-08-06T00:00:00.000Z,1108,1107.68886433,1,2,10,0,0,2026-07-25T00:00:00.000Z!fsrs,2033-03-14T00:00:00.000Z,2278,2278.18510575,1,2,10,0,0,2026-12-18T00:00:00.000Z-->
- branch on less than ::@:: `blt $s, $t, offset`: `if ($s < $t) { goto nPC + offset << 2; }`; implemented by `slt $at, $s, $t; bne $at, $zero, offset;` <!--SR:!fsrs,2030-12-16T00:00:00.000Z,1642,1641.84464192,1,2,9,0,0,2026-06-18T00:00:00.000Z!fsrs,2030-08-04T00:00:00.000Z,1364,1364.2081061,1,2,10,0,0,2026-11-09T00:00:00.000Z-->
- branch on less than or equal to ::@:: `ble $s, $t, offset`: `if ($s <= $t) { goto nPC + offset << 2; }`; implemented by `slt $at, $t, $s; beq $at, $zero, offset;` <!--SR:!fsrs,2032-12-12T00:00:00.000Z,2210,2210.21956418,1,2,10,0,0,2026-11-24T00:00:00.000Z!2028-09-27,997,381-->
- branch on not equal to zero ::@:: `bnez $s, offset`: `if ($s != 0) { goto nPC + offset << 2; }`; implemented by `bne $s, $zero, offset;` <!--SR:!2028-03-26,812,436!2028-02-07,781,436-->
- load address ::@:: `la $d, addr`: `$d = &addr;`, but `addr` is an address or label; implemented by `lui $at, addr[16:32]; ori $d, $at, addr[0:16];` <!--SR:!2030-08-06,1549,375!2028-05-30,896,350-->
- load immediate ::@:: `li $d, imm`: `$d = imm;`, but `imm` is a 32-bit unsigned integer; implemented by `lui $at, imm[16:32]; ori $d, $at, imm[0:16];` <!--SR:!2030-05-03,1463,370!fsrs,2030-10-19T14:16:33.829Z,1590,1589.66330278,1,2,9,0,0,2026-06-12T14:16:33.829Z-->
- move ::@:: `mov $d, $s`: `$d = $s;`; implemented by `or $d, $zero, $s;` <!--SR:!2027-01-12,517,401!fsrs,2033-04-01T00:00:00.000Z,2290,2289.84456444,1,2,10,0,0,2026-12-24T00:00:00.000Z-->
- negate ::@:: `neg $d, $s`: `$d = -$s;`; implemented by `subu $d, $zero, $s;` <!--SR:!fsrs,2032-08-19T00:00:00.000Z,2118,2117.78354417,1,2,10,0,0,2026-11-01T00:00:00.000Z!2026-12-30,506,401-->
- not ::@:: `not $d, $s`: `$d = ~$s;`; implemented by `nor $d, $zero, $s;` <!--SR:!2027-05-11,597,335!fsrs,2030-11-19T14:16:29.416Z,1621,1620.54541606,1,2,9,0,0,2026-06-12T14:16:29.416Z-->
- pop ::@:: `pop [$d=$ra]`: pops a 32-bit value from the stack to `$d`; implemented by `lw $d, 0($sp); addi $sp, $sp, 4;` <!--SR:!fsrs,2030-09-01T00:00:00.000Z,1382,1382.49131002,1,2,10,0,0,2026-11-19T00:00:00.000Z!2027-01-04,513,401-->
    - pop / usage ::@:: In practice, when you want to pop multiple values at once \(e.g. popping extra arguments from the stack\), using multiple `pop` is inefficient. Instead, you retrive the multiple values directly using `lw` using offsets from `$sp`, then adjust `$sp` upward apporpriately to shrink the stack. <!--SR:!fsrs,2032-11-27T00:00:00.000Z,2194,2194.18434604,1,2,10,0,0,2026-11-25T00:00:00.000Z!fsrs,2032-08-25T00:00:00.000Z,2122,2121.81441071,1,2,10,0,0,2026-11-03T00:00:00.000Z-->
- push ::@:: `push [$s=$ra]`: pushes the 32-bit value of `$s` to the stack; implemented by `addi $sp, $sp, -4; sw $s, 0($sp);` <!--SR:!fsrs,2032-11-22T00:00:00.000Z,2190,2190.17281116,1,2,10,0,0,2026-11-24T00:00:00.000Z!2027-02-03,534,401-->
    - push / usage ::@:: In practice, when you want to push multiple values at once \(e.g. pushing extra arguments to the stack\), using multiple `push` is inefficient. Instead, you adjust `$sp` downward enough to grow the stack to accommodate the new values, then save the multiple values directly using `sw` using offsets from `$sp`. <!--SR:!fsrs,2031-06-20T00:00:00.000Z,1767,1766.65845187,1,2,10,0,0,2026-08-18T00:00:00.000Z!2027-01-26,526,401-->
- set on greater than ::@:: `sgt $d, $s, $t`: `$d = $s > $t;`; implemented by `slt $d, $t, $s;` <!--SR:!2026-12-28,504,401!2027-01-31,537,401-->
- set on greater than or equal to ::@:: `sge $d, $s, $t`: `$d = $s >= $t`; implemented by `slt $at, $s, $t; xori $d, $at, 1;` <!--SR:!fsrs,2031-08-21T00:00:00.000Z,1812,1812.0987331,1,2,10,0,0,2026-09-04T00:00:00.000Z!fsrs,2031-05-25T00:00:00.000Z,1763,1762.51909974,1,2,10,0,0,2026-07-27T00:00:00.000Z-->

Note that some pseudo-instructions have {@{the same name as some of the _real_ instructions}@}. Whether the instruction or the pseudo-instruction is {@{used depends on the operands}@}. For example, {@{the load word `lw` instruction}@} has {@{several related pseudo-instructions of the same name that does the same thing}@} but {@{for operands not following the format `lw $t, $s(offset)`}@}, which are provided for {@{convenience, e.g. loading data addressed by a label (`lw $t, label`), etc.}@}. <!--SR:!fsrs,2032-08-14T00:00:00.000Z,2126,2125.84414965,1,2,10,0,0,2026-10-19T00:00:00.000Z!fsrs,2032-05-29T00:00:00.000Z,2065,2065.28037757,1,2,10,0,0,2026-10-03T00:00:00.000Z!fsrs,2032-10-17T00:00:00.000Z,2174,2174.1163828,1,2,10,0,0,2026-11-04T00:00:00.000Z!2030-07-24,1545,383!fsrs,2032-05-01T00:00:00.000Z,2045,2045.03582523,1,2,10,0,0,2026-09-25T00:00:00.000Z!fsrs,2032-09-22T00:00:00.000Z,2154,2154.0218629,1,2,10,0,0,2026-10-30T00:00:00.000Z-->

\(__this course__: Some questions may {@{require you to not use any pseudo-instructions}@}.\) <!--SR:!fsrs,2030-12-23T00:00:00.000Z,1648,1648.40853155,1,2,9,0,0,2026-06-19T00:00:00.000Z-->

## procedures

In {@{higher level programming languages}@}, we have {@{functions/procedures/subroutines for to group related code and reuse them}@}. In MIPS, we can {@{emulate this feature}@}. Note that a high-level language compiler {@{does essentially the same thing when compiling your program, but they are abstracted away}@}. <!--SR:!fsrs,2033-02-01T00:00:00.000Z,2250,2250.23504184,1,2,10,0,0,2026-12-05T00:00:00.000Z!2027-01-02,508,401!fsrs,2033-04-15T00:00:00.000Z,2302,2302.10323962,1,2,10,0,0,2026-12-26T00:00:00.000Z!fsrs,2032-11-12T00:00:00.000Z,2186,2186.16037489,1,2,10,0,0,2026-11-18T00:00:00.000Z-->

Overall, to call a procedure in MIPS, the caller needs to {@{place the arguments/parameters in specified locations, then transfer control \(jump and link\) to the callee}@}. Then, the callee {@{pushes `$ra` to the stack, acquires the necessary resources, and performs its task}@}. Finally, {@{the callee places the return value \(if any\) in a specified location, pops the stack to `$ra`, and return control \(return\) to the caller}@}. The caller then {@{may access the return value for further use}@}. The specified locations are specified by {@{a calling convention}@}. Note that {@{if you do not call any other procedures in your procedure and your procedure does not modify `$ra` explicitly}@}, you can {@{skip pushing `$ra` to the stack at the beginning and popping `$ra` from the stack at the end}@}. \(__this course__: In this course, we use {@{the [O32 calling convention](#O32%20calling%20convention)}@}.\) <!--SR:!2027-01-01,512,401!fsrs,2033-02-17T00:00:00.000Z,2258,2258.22586073,1,2,10,0,0,2026-12-13T00:00:00.000Z!2027-01-15,519,401!fsrs,2032-06-14T00:00:00.000Z,2065,2065.28037757,1,2,10,0,0,2026-10-19T00:00:00.000Z!fsrs,2033-04-14T00:00:00.000Z,2301,2300.67538699,1,2,10,0,0,2026-12-26T00:00:00.000Z!fsrs,2032-06-04T00:00:00.000Z,2057,2057.1859543,1,2,10,0,0,2026-10-17T00:00:00.000Z!fsrs,2033-02-27T00:00:00.000Z,2266,2266.2125374,1,2,10,0,0,2026-12-15T00:00:00.000Z!2026-12-28,508,401-->

Also take note of {@{callee-saved \(preserved on call\) and caller-saved registers}@}. _Callee-saved_ means {@{the register value is the same before and after calling a procedure}@}. Note this does not mean {@{the register value cannot change during the procedure, just that the register value must be restored before returning}@}. One way to do so is {@{if the registers need to be modified during the procedure, save them to the stack and restore them before returning}@}. _Caller-saved_ means {@{there is no guarantee that the register value is the same before and after calling a procedure}@}. Note this does not mean {@{the register value _must_ change during the procedure, just that the caller cannot _rely_ on it being the same}@}. <!--SR:!fsrs,2032-07-30T00:00:00.000Z,2102,2101.64891634,1,2,10,0,0,2026-10-28T00:00:00.000Z!fsrs,2032-07-09T00:00:00.000Z,2085,2085.49635471,1,2,10,0,0,2026-10-24T00:00:00.000Z!2026-12-29,505,401!2026-12-27,503,401!fsrs,2031-04-27T00:00:00.000Z,1729,1729.35327207,1,2,9,0,0,2026-08-02T00:00:00.000Z!fsrs,2032-11-19T00:00:00.000Z,2189,2188.74082959,1,2,10,0,0,2026-11-22T00:00:00.000Z-->

If you follow the above steps, {@{nested procedures \(calling procedures inside procedures\) and recursion \(procedure calling itself\)}@} works automagically. There is an optimization for {@{procedures not calling any other procedures}@}: it can skip {@{saving `$ra` to the stack, since `$ra` is not modified \(unless the procedure modifies it explicitly\)}@}. <!--SR:!2027-11-13,715,424!2027-10-24,702,424!2027-11-05,711,424-->

## memory layout

A typical MIPS program memory is {@{addressed by 32-bit unsigned integers}@}. Thus, there are {@{2<sup>32</sup> memory byte locations, or 2<sup>30</sup> memory _word_ locations}@}. <!--SR:!fsrs,2033-04-21T00:00:00.000Z,2310,2310.06785514,1,2,10,0,0,2026-12-24T00:00:00.000Z!fsrs,2033-01-01T00:00:00.000Z,2222,2222.23508615,1,2,10,0,0,2026-12-02T00:00:00.000Z-->

It can be separated into {@{5 segments}@}: {@{\(in increasing address\) reserved, text, static data, dynamic data, and stack}@}. Tbe text segment {@{_usually_ starts from 0x0040&nbsp;0000}@}. The static data {@{_usually_ starts from 0x1000&nbsp;0000}@} \(e.g. MARS {@{uses 0x1001&nbsp;0000}@}\), and is somewhat related to {@{the global pointer `$gp` \(e.g. MARS uses 0x1000&nbsp;8000\)}@}. The dynamic data {@{comes after the static data \(no fixed memory address though\)}@}. The stack is {@{different}@}: {@{the previous segments}@} {@{grows in size towards increasing address}@}, but the stack {@{grows in size towards decreasing address}@}. It {@{_usually_ starts from 0x7fff&nbsp;fffc \(0x8000&nbsp;0000 – 0x4\)}@} \(e.g. MARS {@{uses 0x7fff&nbsp;effc}@}\), stored in {@{the stack pointer `$sp`}@}, and {@{_decreases_ as it grow in size}@}. <!--SR:!fsrs,2032-12-27T00:00:00.000Z,2218,2218.23103427,1,2,10,0,0,2026-12-01T00:00:00.000Z!fsrs,2032-10-08T00:00:00.000Z,2158,2158.04303497,1,2,10,0,0,2026-11-11T00:00:00.000Z!fsrs,2032-09-18T00:00:00.000Z,2142,2141.95223489,1,2,10,0,0,2026-11-07T00:00:00.000Z!2029-10-13,1304,401!fsrs,2032-10-28T00:00:00.000Z,2174,2174.1163828,1,2,10,0,0,2026-11-15T00:00:00.000Z!fsrs,2031-05-23T00:00:00.000Z,1750,1750.09259066,1,2,10,0,0,2026-08-07T00:00:00.000Z!2030-10-21,1631,401!2028-04-19,807,444!2028-04-26,814,444!2028-06-05,849,444!2028-03-31,788,444!2028-04-10,797,444!2028-03-27,784,444!2028-04-01,789,444!2028-03-29,786,444-->

The text segment {@{holds your code}@}, corresponding to {@{the `.text` segment in your assembly file}@}. <!--SR:!fsrs,2032-06-09T00:00:00.000Z,2061,2061.23375242,1,2,10,0,0,2026-10-18T00:00:00.000Z!fsrs,2032-11-22T00:00:00.000Z,2194,2194.18434604,1,2,10,0,0,2026-11-20T00:00:00.000Z-->

The static data segment {@{holds global variables}@}, corresponding to {@{the `.data` segment in your assembly file}@}. <!--SR:!fsrs,2032-12-01T00:00:00.000Z,2201,2200.77242742,1,2,10,0,0,2026-11-22T00:00:00.000Z!fsrs,2032-07-20T00:00:00.000Z,2094,2093.57484669,1,2,10,0,0,2026-10-26T00:00:00.000Z-->

The dynamic data segment is {@{the heap, and is allocated using `malloc` in C \(e.g. C++, Java: `new`\)}@}. It does not {@{correspond to any segment in your assembly file}@}. <!--SR:!fsrs,2033-02-23T00:00:00.000Z,2266,2266.2125374,1,2,10,0,0,2026-12-11T00:00:00.000Z!2027-01-09,518,401-->

The stack segment is {@{automatic storage, used to store local variables in higher level programming language}@}. It does not {@{correspond to any segment in your assembly file}@}. In MIPS, you use it to {@{store extra local variables more than that allowed by the number of registers, and the return address `$ra`}@}. To manipulate this segment, you can use {@{the pseudo-instructions `push` and `pop` to push or pop a 32-bit value to the stack}@}, which manipulates this segment {@{like the data structure _stack_, last-in first-out \(hence its name\)}@}. \(See above for what real instructions they translate to.\) The {@{address of the stack top}@} is {@{stored in `$sp`}@}. <!--SR:!fsrs,2032-12-27T00:00:00.000Z,2222,2222.23508615,1,2,10,0,0,2026-11-27T00:00:00.000Z!fsrs,2033-04-18T00:00:00.000Z,2307,2307.21123377,1,2,10,0,0,2026-12-24T00:00:00.000Z!fsrs,2032-07-25T00:00:00.000Z,2098,2097.61236858,1,2,10,0,0,2026-10-27T00:00:00.000Z!fsrs,2032-07-04T00:00:00.000Z,2081,2081.45554851,1,2,10,0,0,2026-10-23T00:00:00.000Z!fsrs,2032-06-19T00:00:00.000Z,2069,2069.32583277,1,2,10,0,0,2026-10-20T00:00:00.000Z!fsrs,2032-10-31T00:00:00.000Z,2174,2174.1163828,1,2,10,0,0,2026-11-18T00:00:00.000Z!2027-01-01,507,401-->

## addressing modes

MIPS \(MIPS I\) have {@{only one addressing mode: base + displacement}@}. <!--SR:!fsrs,2032-09-09T00:00:00.000Z,2134,2133.90042994,1,2,10,0,0,2026-11-06T00:00:00.000Z-->

\(__this course__: whole paragraph\) However, for this course, we consider addressing mode {@{to include referencing data, not just referencing memory in operands}@}. If so, we have {@{5 addressing mode}@}: {@{immediate, register, base \(+ displacement\)}@}, {@{PC-relative, and pseudo-direct addressing}@}. <!--SR:!fsrs,2032-08-24T00:00:00.000Z,2122,2121.81441071,1,2,10,0,0,2026-11-02T00:00:00.000Z!fsrs,2032-12-22T00:00:00.000Z,2218,2218.23103427,1,2,10,0,0,2026-11-26T00:00:00.000Z!fsrs,2032-11-20T00:00:00.000Z,2190,2190.17281116,1,2,10,0,0,2026-11-22T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

- immediate addressing ::@:: Not really an addressing mode... It refers to the 16-bit immediate field in an I instruction. <!--SR:!fsrs,2032-12-12T00:00:00.000Z,2206,2206.21232104,1,2,10,0,0,2026-11-28T00:00:00.000Z!fsrs,2032-11-17T00:00:00.000Z,2190,2190.17281116,1,2,10,0,0,2026-11-19T00:00:00.000Z-->
- register addressing ::@:: Not really an addressing mode... It refers to the register fields in an R or I instruction. <!--SR:!2027-01-23,523,401!fsrs,2033-04-30T00:00:00.000Z,2317,2316.60169086,1,2,10,0,0,2026-12-26T00:00:00.000Z-->
- base \(+ displacement\) addressing ::@:: Some I instructions interpret the 16-bit immediate field as an address offset from the value of the `$s` register. The `$s` is known as the _base_ and the offset is known as the _displacement_. The operand is written as `offset($s)`. <!--SR:!2027-01-18,522,401!fsrs,2032-11-07T00:00:00.000Z,2182,2182.14685601,1,2,10,0,0,2026-11-17T00:00:00.000Z-->
- PC-relative addressing ::@:: Some I instructions interpret the 16-bit immediate field as an address offset from the program counter \(PC\). These instructions are branch instructions. <p> The address offset is in _words_ \(4 bytes\), not _bytes_, since instructions are aligned to words. The address offset \(multiplied by 4\) is added to nPC \(or `PC+4`\) to find the branch target \(the reason is mentioned above\). This means instructions up to 2<sup>15</sup> words/instructions or 128 kiB away are addressable. <p> Simply put, the branch address is `nPC + offset << 2` or `PC + 4 + offset << 2`. <!--SR:!fsrs,2029-09-10T00:00:00.000Z,1137,1137.10219726,1,2,10,0,0,2026-07-31T00:00:00.000Z!2027-01-30,530,401-->
- pseudo-direct addressing ::@:: The J instructions interpret the 26-bit pseudo-address as the jump target. <p> The address pseudo-address is in _words_ \(4 bytes\), not _bytes_, since instructions are aligned to words. So it can address the 28 lower bits of a 32-bit address or 256 MiB of memory, with the 2 lower bits always being 0. The 4 upper bits of a 32-bit address are provided by the 4 upper bits of the program counter \(PC\). This explains why it is called a "pseudo-address". <p> Simply put, the jump address is `(nPC & 0xf0000000) | (offset << 2)`. Note the `&` operates on `nPC` instead of `PC`. <!--SR:!fsrs,2032-09-04T00:00:00.000Z,2130,2129.87276382,1,2,10,0,0,2026-11-05T00:00:00.000Z!fsrs,2031-04-10T00:00:00.000Z,1734,1733.5039585,1,2,10,0,0,2026-07-11T00:00:00.000Z-->

A problem with PC-relative addressing is that {@{the branch target may be too far away}@}. The assembler {@{may rewrite a branch instruction as a branch instruction followed by a jump instruction, so that pseudo-direct addressing can be used}@}. If pseudo-direct addressing is insufficient, {@{storing the 32-bit address into a register and using `jr` suffices}@}. <!--SR:!2027-01-03,512,401!fsrs,2032-07-30T00:00:00.000Z,2102,2101.64891634,1,2,10,0,0,2026-10-28T00:00:00.000Z!2027-01-13,522,401-->

## interrupt

{@{An _interrupt_, _exception_, or _trap_}@} is {@{a request for the processor to interrupt currently executing code \(when permitted\), so that the event can be processed in a timely manner}@}. MIPS {@{supports interrupts}@}. <!--SR:!2027-01-23,530,401!2027-01-08,517,401!2027-01-19,523,401-->

When {@{an interrupt occurs}@}, control {@{jumps to a predefeined address containing instructions to handle the interrupt}@}. {@{The address of the interrupted instruction}@} is {@{saved to an _exception program counter_ \(EPC\)}@}, so that {@{the interrupt handler can _choose_ to resume the interrupted code using `jr` \(jump register\)}@}. <!--SR:!fsrs,2033-01-11T00:00:00.000Z,2230,2230.24019752,1,2,10,0,0,2026-12-04T00:00:00.000Z!fsrs,2032-06-14T00:00:00.000Z,2065,2065.28037757,1,2,10,0,0,2026-10-19T00:00:00.000Z!2027-01-16,523,401!fsrs,2032-08-04T00:00:00.000Z,2106,2105.68415047,1,2,10,0,0,2026-10-29T00:00:00.000Z!fsrs,2033-02-06T00:00:00.000Z,2254,2254.23087863,1,2,10,0,0,2026-12-06T00:00:00.000Z-->

A common interruption cause is {@{signed integer overflow in arithmetic operations, e.g. `add`, `addi`, and `subi`}@}. Note that {@{their unsigned counterparts, e.g. `addu`, `addiu`, and `subu`, do _not_ interrupt even if there are \(unsigned\) integer overflows}@}. <!--SR:!fsrs,2032-10-13T00:00:00.000Z,2162,2162.0629296,1,2,10,0,0,2026-11-12T00:00:00.000Z!fsrs,2030-12-11T00:00:00.000Z,1638,1637.66089873,1,2,9,0,0,2026-06-17T00:00:00.000Z-->

## floating point

MIPS optionally supports {@{IEEE754 single-precision and double-precision formats}@}. It is handled by {@{an optional floating-point unit \(FPU\), referred to as coprocessor 1 \(CP1\)}@}. <!--SR:!2027-11-07,713,424!2027-11-06,712,424-->

It has its own {@{registers}@}. There are {@{32 32-bit registers}@}, each named {@{`$f_`, where the underscore is an integer in between 0 and 31 \(inclusive\)}@}. Each even-numbered register represents {@{a single-precision format number}@}. Alternatively, each even-numbered register along with the next odd-numbered register represent {@{a double-precision format number}@}. The lower/even-numbered register {@{contains the lower bits}@}, e.g. {@{`$f1:$f0` but not `$f2:$f1` or `$f0:$f1`}@}. These registers are directly accessible {@{from the coprocessor only}@}, so {@{they cannot be used in normal instructions directly}@}. Also, the zeroth floating-point register `$f0` is {@{a normal register instead of always holding 0 like `$zero`}@}. \(Of course, for MIPS64, all of the above is slightly different...\) <!--SR:!2027-10-23,700,424!2027-12-07,735,424!2027-10-21,699,424!2027-10-26,703,424!2027-11-17,718,424!2027-12-22,748,424!2027-09-28,679,424!2027-09-25,677,424!2027-10-03,684,424!2027-11-05,712,424-->

It also has its own {@{instructions}@}. They are listed in [§ floating-point instructions](#floating-point%20instructions). Most of them can only use {@{the coprocessor registers}@}. Common suffixes include {@{-`c1` for "coprocessor 1"}@} and {@{-`.s` and -`.d` for "single-precision" and "double-precision" respectively}@}. There are also interesting differences from normal instructions: <!--SR:!2027-10-21,699,424!2027-10-17,696,424!2027-10-14,693,424!2027-09-27,678,424-->

- arithmetic operations ::@:: Multiplication and division store the result into the destination register instead of special registers, similar to other arithmetic operations. <!--SR:!2027-10-11,691,424!2027-10-04,684,424-->
- comparison ::@:: There is a boolean flag storing the result of the last comparison instruction `c.*.s` or `c.*.d`, which are then used by `b1ct` \(branch if the flag is true\) and `b1cf` \(branch if the flag is false\). <!--SR:!2027-10-20,699,424!2027-10-25,702,424-->
- data transfer ::@:: Since immediate operands cannot store floating point numbers, registers are transferred using `ldc1`, `lwc1`, `sdc1`, and `swc1`. Constants are stored somewhere in the main memory, and then referenced by `offset($gp)`. <!--SR:!2027-11-22,722,424!fsrs,2030-07-10T00:00:00.000Z,1452,1451.94584468,1,2,9,0,0,2026-07-19T00:00:00.000Z-->
- immediate operands ::@:: They cannot be used to represent floating point numbers because they are too small \(16 bits is less than 32 bits\). <!--SR:!2027-11-02,705,424!2027-10-13,692,424-->
- signedness ::@:: All operations are always signed. <!--SR:!2027-10-15,694,424!2027-11-04,710,424-->

## miscellaneous

### 32-bit immediate

The immediate field can {@{only up to 16 bits}@}. A natural question arises: {@{How do we store a 32-bit signed/unsigned integer}@}? The answer is {@{using `lui` and `ori` together}@}. Since {@{this is a common operation}@}, {@{the pseudo-instruction `li` is available and does the same thing}@}. <!--SR:!2027-02-01,532,401!2027-01-05,514,401!fsrs,2032-06-24T00:00:00.000Z,2073,2073.37029021,1,2,10,0,0,2026-10-21T00:00:00.000Z!2027-01-31,531,401!2027-01-03,509,401-->
