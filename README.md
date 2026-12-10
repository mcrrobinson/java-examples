# java-examples

Worked answers to the weekly worksheets, plus the final coursework, from a first-year Java programming module at the University of Portsmouth (2021). Each folder is a separate small console program, kept here as a record of the exercises and as simple reference examples of basic Java: input handling, loops, arrays, classes and objects.

## Exercises

Folder names follow the worksheet numbering (week number plus worksheet letter).

| Folder | Topic | What the program does | Main class |
| --- | --- | --- | --- |
| `helloworld` | First program | Prints "Hello World" | `helloworld.src.App` |
| `maths` | Arithmetic and `Math` | Circle circumference and area, a cost calculation, distance between two points, journey distance and fuel use | `Maths` |
| `1e` | Input, types, methods | Add, multiply, subtract and divide two numbers; work out an age from birth year and month; convert between Fahrenheit and Celsius | `App` |
| `2g` | Loops with exit conditions | Keep summing user input until a limit is passed, in three variants (any number, primes only, non-factors only), with the option to raise the limit | `App` |
| `3e` | Loops and sentinels | Total the sugar in a meal until "stop" is typed, warn when a maximum is exceeded, and a recycling points counter (not called from `main`) | `App` |
| `4c` | Methods and overloading | `Calculator` class: circle area, distance between points (two overloads), sum and product of a `double[]` | `App` |
| `5b` | Lists | Read strings into an `ArrayList` and count occurrences of a word | `App` |
| `6a` | Classes wrapping arrays | `GradeManager`: store grades, report lowest, highest and average, replace a grade | `Tasks` |
| `6c` | More array-backed classes | Three variations on 6a: battery charging times, likes per post, daily internet speeds | `BatteryTasks`, `LikesTask`, `SpeedsTask` |
| `7b` | Arrays of objects | A building of `SmartLightSwitch` objects with a console menu to toggle a light or move it to another location | `Dashboard` |
| `coursework` | Final coursework | "SmartHome Dashboard Console", described below | `App` |

The original worksheet PDFs are included for three of the exercises:

- [1e worksheet](1e/1e%20-%20Worksheet.pdf)
- [2g worksheet](2g/2g%20-%20Worksheet.pdf)
- [3e worksheet: sugar levels in a meal](3e/3e%20-%20Worksheet%20_Sugar%20levels%20in%20a%20Meal_.pdf)

### Coursework: SmartHome Dashboard Console

A console application that models a building of rooms and smart plugs, each plug having an appliance attached (lamp, TV, computer, phone charger or heater by default). On start-up it asks how many rooms and plugs there are and has you fill them in, then loops over a menu:

| Level | Options |
| --- | --- |
| House | Switch all plugs off or on |
| Room | Switch all plugs in a room off or on, or toggle one device |
| Plug | Switch a plug off or on, change its attached device, move it to a different room |
| System | Add more smart plugs, rooms or appliances |

The data lives in plain arrays inside `SmartBuilding` (`SmartPlug[]`, `SmartRoom[]` and a `String[]` of appliance names), which are copied into larger arrays when more are added. `ConsoleEvents` handles all input, validation and menus.

## Requirements

A JDK (8 or newer should do; nothing beyond the standard library is used). Each folder is also laid out as a VS Code Java project, with sources in `src/`.

## Running

Compile and run from inside an exercise folder, using the main class from the table:

```sh
cd coursework
javac -d bin src/*.java
java -cp bin App
```

`helloworld` declares a package, so compile it from the repository root instead:

```sh
javac -d bin helloworld/src/App.java
java -cp bin helloworld.src.App
```

## Status

These are student exercises, kept as they were written, with no tests and no build tooling. They have not been recompiled recently, so treat them as untested. Known rough edges from reading the code:

- `4c` looks unfinished: `App` calls an instance method through an uninitialised field from a static context and `Calculator` is missing an import, so it is not expected to compile as it stands.
- `maths` question 3 is named `diameterOfCircle` but calculates a cost from a diameter.
- The README files inside each folder are the unmodified VS Code Java template.
