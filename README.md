# Coffee Machine

A beginner-friendly Python coffee machine project with both a procedural version and an object-oriented programming (OOP) version.

## Project versions

### 1. Procedural version

- `main.py` — the original coffee machine program using functions, dictionaries, and global resource/profit variables.
- Run it with:

```bash
python main.py
```

### 2. OOP version

- `main_oop.py` — the OOP version that coordinates the classes below.
- `menu.py` — defines menu items and finds the requested drink.
- `coffee_maker.py` — checks and updates ingredient resources.
- `money_machine.py` — accepts coin payments, calculates change, and tracks profit.
- The OOP version also validates coin input, re-prompting when the input is not a non-negative integer.
- Run it with:

```bash
python main_oop.py
```

## Features

Both versions offer espresso, latte, and cappuccino; check ingredient availability; accept virtual coin payments; calculate change; track profit; display a report; and support the `off` command.

The two versions are kept separately so you can compare procedural programming with OOP.
