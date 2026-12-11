---
aliases:
  - Java error
  - Java errors
tags:
  - flashcard/active/special/academia/HKUST/COMP_1029J/error
  - language/in/English
---

# Java error

## types

There are two types of errors: {@{syntax errors and runtime errors}@}. The former {@{occurs during compilation and is detected by the compiler, while the latter occurs during execution}@}. <!--SR:!2028-07-27,1276,350!2029-01-24,1417,350-->

## exceptions

Java calls runtime errors {@{_exceptions_}@}. They occur when {@{something exceptional or unexpected}@} happens. The program {@{generally crashes}@} when an exception occurs. There are {@{many types of exceptions, such as `ArithmeticException`, `ArrayIndexOutOfBoundsException`, etc.}@} The most general runtime error type is {@{`Exception`}@}. <!--SR:!2028-02-13,1146,350!2028-12-02,1374,350!2027-08-24,1010,350!fsrs,2032-06-21T02:02:22.059Z,2205,2205.25763698,1,2,10,0,0,2026-06-08T02:02:22.059Z!2028-08-03,1280,350-->

## catching exceptions

Sometimes, we can {@{handle some exceptions using `try...catch`}@}. It consists of {@{a statement block, and one or more exception types, exception names, and exception handler statement blocks}@}: <!--SR:!2028-02-16,1147,350!fsrs,2032-10-11T00:00:00.000Z,2286,2286.24042174,1,2,10,0,0,2026-07-09T00:00:00.000Z-->

```Java
try {
  statements;
} catch (ExceptionTypes exceptionNames) {
  statements;
}
```

Multiple {@{`catch`es are allowed}@}. Additionally, to use {@{the same exception handler statement block to handle multiple exception types}@}, one can use {@{`|` to concatenate multiple exception types in `catch`}@}, like {@{`catch (ExceptionType1 | ExceptionType2 | ExceptionType3 exc)`}@}. <!--SR:!2028-04-13,1191,350!2032-02-17,2192,330!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

{@{The semantics of the `try...catch` statement}@} is that {@{the statement block directly after the `try` are executed}@}. If there are no {@{exceptions, the `try...catch` statement finishes}@}. When {@{an exception is thrown in `try` statements}@}, {@{the execution of `try` statement block}@} stops. {@{The exception types in `catch`}@} are {@{checked in appearance order}@}. {@{The first `catch` with an exception type}@} that is {@{the same class as or a base class of the thrown exception type}@} is selected. {@{The statement block directly after the selected `catch`}@} is {@{executed and the `try...catch` statement finishes}@}. If no {@{`catch` clauses match}@}, {@{the exception continues to propagate upwards}@}. If {@{the exception reaches further upward from the main method}@}, {@{the program usually crashes}@}. <!--SR:!2029-01-13,1406,350!fsrs,2033-07-23T00:00:00.000Z,2433,2433.01495803,1.98030797,2,11,0,0,2026-11-24T00:00:00.000Z!2028-06-22,1247,350!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->
