---
aliases:
  - Java object
  - Java objects
tags:
  - flashcard/active/special/academia/HKUST/COMP_1029J/object
  - language/in/English
---

# Java object

A Java class is never complete without teaching objects!

To help with debugging objects, one can use {@{the [object bench](BlueJ.md#object%20bench)}@} in BlueJ. <!--SR:!fsrs,2033-09-29T00:00:00.000Z,2626,2625.81380861,1,2,10,0,0,2026-07-22T00:00:00.000Z-->

## almost everything is an object

In Java, {@{everything except for primitive types}@} are objects. Primitive types include {@{8 types: `boolean`, `byte`, `char`, `double`, `float`, `short`, `int`, and `long`}@}. <!--SR:!2028-01-20,1125,350!fsrs,2035-04-11T00:00:00.000Z,3028,3028.25564389,1,2,11,0,0,2026-12-26T00:00:00.000Z-->

## equality

Comparing equality of objects uses {@{`equals` in most cases. Non-objects always use `==`}@}. <!--SR:!2027-09-06,1019,350-->

This explains why `equals` is used instead of `==` for `String`s in [string § equality](string.md#equality).

## class

To create an object, one needs to first create a class. A class consists of {@{a name, fields (i.e. properties of an object), and methods}@}: <!--SR:!2029-02-14,1430,350-->

```Java
public class Name {
  int aField;
  String anotherField = "asd";

  Name(int aField) {
    this.aField = aField;
  }

  void aMethod(String arg1, int arg2) {
    System.out.println(arg1 + aField + String.valueOf(arg2));
  }

  static void aStaticMethod() {
    System.out.println("aStaticMethod");
  }
}
```

To make the class accessible to code in other files, {@{prepend `public` before `class` and ensure the file containing the class has the same filename (excluding the `.java` extension) as the class name. In this example, `Name.java` is the filename}@}. <!--SR:!2027-06-07,873,330-->

Then to create an object, one uses {@{`new`}@}: <!--SR:!2027-05-15,900,330-->

```Java
Name nameObject = new Name(42);
```

The above object stored under `nameObject` is also called {@{an _instance_ of the class `Name`}@}. <!--SR:!2028-10-11,1331,350-->

## method

A method consists of {@{a return type, name, parameters, parameter names, and a statement block}@}: <!--SR:!fsrs,2034-03-25T00:00:00.000Z,2752,2751.77450859,1,2,10,0,0,2026-09-11T00:00:00.000Z-->

```Java
ReturnType name(ParameterTypes parameterNames) {
  statements;
}
```

Using the example above:

```Java
void aMethod(String arg1, int arg2) {
  System.out.println(arg1 + aField + String.valueOf(arg2));
}
```

The return type indicates {@{the type of the method output}@}. The `void` type is {@{a special return type indicating no method output}@}. To return a non-`void` value, use {@{`return`, like `return valueOfReturnType;`}@}. <!--SR:!2028-05-23,1224,350!2028-02-04,1136,350!fsrs,2034-03-24T00:00:00.000Z,2755,2755.16810621,1,2,10,0,0,2026-09-07T00:00:00.000Z-->

The parameter types indicates {@{the types of the method inputs}@}. It is possible to have {@{no parameters}@}. Each parameter is {@{separated by `,`, with the parameter type appearing before the parameter name}@}. <!--SR:!2028-01-23,1128,350!fsrs,2034-06-14T00:00:00.000Z,2813,2812.77203471,1,2,11,0,0,2026-10-01T00:00:00.000Z!2028-10-15,1335,350-->

### constructor

A constructor is {@{a special method that is called when you create an object of that class using `new`}@}. It consists of {@{a name that must be the same as the class name, parameter types, parameter names, and statements}@}: <!--SR:!2031-08-02,2029,330!fsrs,2030-06-10T00:00:00.000Z,1367,1367.39526887,5.00637887,2,10,0,0,2026-09-12T00:00:00.000Z-->

```Java
ClassName(ParameterTypes parameterNames) {
  statements;
}
```

Using the example above:

```Java
Name(int aField) {
  this.aField = aField;
}
```

### static

By {@{adding `static`}@} before {@{the return type of a method}@}, the method can be {@{called without creating an object first}@}. {@{The restriction}@} is that {@{non-`static` methods and non-`static` fields}@} cannot be {@{accessed directly without an object, as there are no objects to access them on}@}. For example, invoking `aStaticMethod` in the above example: <!--SR:!fsrs,2035-02-10T00:00:00.000Z,2985,2984.65583044,1,2,11,0,0,2026-12-09T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z!fsrs,2026-12-27T00:00:00.000Z,8,8.2956,1,2,1,0,0,2026-12-19T00:00:00.000Z-->

```Java
Name name = new Name(42);
name.aMethod("42", 42);
// Name.aMethod("42", 42); // compilation error
Name.aStaticMethod();
```

Importantly, {@{the `main` method}@} is `static` and has the following form: <!--SR:!fsrs,2034-08-10T00:00:00.000Z,2853,2853.33862197,1,2,11,0,0,2026-10-18T00:00:00.000Z-->

```Java
public static void main(String[] args) {
  System.out.println("Hello, world!");
}
```
