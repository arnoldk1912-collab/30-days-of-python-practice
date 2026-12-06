# 🐍 30 Days of Python — Practice Repository

> A hands-on Python learning log: 20 scripts, 3,200+ lines of code, and every concept written by hand — no copy-paste.

[![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Commits](https://img.shields.io/github/commit-activity/t/arnoldk1912-collab/30-days-of-python-practice?color=brightgreen)](https://github.com/arnoldk1912-collab/30-days-of-python-practice/commits/main)
[![Last Commit](https://img.shields.io/github/last-commit/arnoldk1912-collab/30-days-of-python-practice)](https://github.com/arnoldk1912-collab/30-days-of-python-practice/commits/main)
[![Repo Size](https://img.shields.io/github/repo-size/arnoldk1912-collab/30-days-of-python-practice)](https://github.com/arnoldk1912-collab/30-days-of-python-practice)
[![Stars](https://img.shields.io/github/stars/arnoldk1912-collab/30-days-of-python-practice?style=social)](https://github.com/arnoldk1912-collab/30-days-of-python-practice)

---

## 📌 About This Project

This repository is my day-by-day Python practice log. Instead of watching tutorials passively, I write every exercise by hand, run it, break it, and then explain *why* it works in inline comments — so the file itself doubles as a reference card.

The goal: build the programming foundation required for **data analysis** — clean logic, reusable functions, and the habit of testing code instead of assuming it works.

**Current position:** Day 16 of 30 · Functions module complete through **Concept 11 (Lambda Functions)** · 35 commits and counting.

### At a glance

| Metric | Value |
| :--- | :--- |
| 📅 Started | 02 Aug 2026 |
| 📈 Current stage | Functions → Lambda |
| 📝 Scripts written | 24 (20 committed) |
| 🧮 Lines of Python | 3,204 |
| 🔁 Commits | 35 |
| 🎯 Focus | Python fundamentals for Data Analysis |

---

## 🧠 Skills Matrix

Honest self-assessment — ✅ comfortable, 🟡 can use with reference, 🔵 currently learning.

| Skill | Level | Evidence |
| :--- | :---: | :--- |
| Variables & data types | ✅ | Variables.py (local) |
| Strings & string methods | ✅ | [Strings.py](30%20Days%20of%20python/Strings.py) · [string exercise](30%20Days%20of%20python/string%20exercise.py) |
| Operators & expressions | ✅ | [Operators v1.py](30%20Days%20of%20python/Operators%20v1.py) |
| Lists | ✅ | [List 30 days of python.py](30%20Days%20of%20python/List%2030%20days%20of%20python.py) |
| Tuples | ✅ | [Tuple 30 days of python.py](30%20Days%20of%20python/Tuple%2030%20days%20of%20python.py) |
| Sets | ✅ | [Set 30 days of python.py](30%20Days%20of%20python/Set%2030%20days%20of%20python.py) |
| Dictionaries | ✅ | [Dictionaries 30 days of python.py](30%20Days%20of%20python/%20Dictionaries%2030%20days%20of%20python.py) |
| Conditionals (if/elif/else, nesting, logic operators) | ✅ | [Conditionals 30 days of python.py](30%20Days%20of%20python/Conditionals%2030%20days%20of%20python.py) |
| Loops (while, for, break, continue, nested, enumerate) | ✅ | [Loops pratice.py](30%20Days%20of%20python/Loops%20pratice.py) · [For loops practice.py](30%20Days%20of%20python/For%20loops%20practice.py) |
| Functions — parameters, return, defaults, scope | ✅ | [Functions.py](30%20Days%20of%20python/Functions.py) |
| Functions — loops, `*args`, `**kwargs`, composition | ✅ | [Functions_tasks.py](30%20Days%20of%20python/Functions_tasks.py) |
| Lambda functions & `sorted(key=)` | 🔵 | [Concept 11](30%20Days%20of%20python/Functions_tasks.py#L619) |
| File handling, modules, comprehensions | ⏳ | Upcoming |

---

## 📚 Topics Covered

### 01 · Python Foundations
Variables · dynamic typing · `type()` · `len()` · f-strings · type casting · input/output · arithmetic, comparison, logical and assignment operators · operator precedence.

### 02 · Strings
Indexing and slicing · immutability · `.upper()` / `.lower()` / `.title()` / `.capitalize()` · `.strip()` / `.replace()` / `.split()` · concatenation · `in` for substring checks · string formatting.

### 03 · Core Collections
| Structure | What I practised |
| :--- | :--- |
| **List** | creation, indexing, slicing, `append`, `insert`, `remove`, `pop`, `sort`, `copy`, nesting |
| **Tuple** | immutability, packing/unpacking, indexing, conversion between list ↔ tuple |
| **Set** | uniqueness, `add`, `remove`, union, intersection, difference, subset checks |
| **Dictionary** | key-value access, `get`, `keys`, `values`, `items`, nested dictionaries, safe lookup |

### 04 · Control Flow
`if` / `elif` / `else` · nested conditions · ternary (shorthand) `if` · `and` / `or` / `not` · truthy vs falsy values.

### 05 · Loops
`while` loops · `for` loops · `range()` · `enumerate()` · `break` · `continue` · nested loops · loop-else · accumulators and counters.

### 06 · Functions (deep dive — 11 concepts)
1. Defining vs. calling
2. Parameters and arguments
3. Return vs. print
4. Default parameters
5. Local vs. global scope
6. `if` / `elif` / `else` inside functions
7. Loops inside functions (accumulator, counter, filter, dictionary walk)
8. `*args` — arbitrary positional arguments
9. `**kwargs` — arbitrary keyword arguments
10. Functions calling other functions (composition)
11. **Lambda functions** and `sorted(key=lambda ...)`

### 07 · Debugging Habits
Reading `NameError` and `TypeError` messages · isolating a failing concept in a scratch file · printing intermediate values instead of guessing · commenting every non-obvious line with *why*, not *what*.

---

## 🗂️ Project Structure

```text
30-days-of-python-practice/
├── README.md
├── 30 Days of python/
│   ├── Variables.py                  # data types, len(), f-strings
│   ├── Variable exercises.1.py       # type checks and conversions
│   ├── Variable exercises.2.py
│   ├── Strings.py                    # string fundamentals
│   ├── string exercise.py            # string drills
│   ├── string challenge.py           # timed string challenge
│   ├── Operators v1.py               # arithmetic & comparison
│   ├── operators exercises.py
│   ├── List 30 days of python.py     # list methods deep dive
│   ├── List Exerises 1.py
│   ├── List Exerise 2..py
│   ├── Tuple 30 days of python.py
│   ├── Tuple exercises_1.py
│   ├── Set 30 days of python.py
│   ├── set exercises.py
│   ├── Dictionaries 30 days of python.py
│   ├── Dictionaries Exerise.py
│   ├── Conditionals 30 days of python.py   # if/elif/else + nesting
│   ├── Loops pratice.py                    # while, break, continue
│   ├── For loops practice.py               # for, range, enumerate
│   ├── Functions.py                        # core function concepts
│   ├── Functions_tasks.py                  # Concepts 1–11 + solo tasks
│   ├── Task.py                             # real-world data cleaning task
│   └── Error info.py                       # error messages reference
└── .venv/                                  # local virtual environment
```

---

## 📈 Progress Tracker

### 30-Day Plan

| Day | Topic | Status |
| :---: | :--- | :---: |
| 1 | Python basics & setup | ✅ |
| 2 | Variables | ✅ |
| 3 | Strings | ✅ |
| 4 | Operators | ✅ |
| 5 | Lists | ✅ |
| 6 | Tuples | ✅ |
| 7 | Sets | ✅ |
| 8 | Dictionaries | ✅ |
| 9 | Collections combined practice | ✅ |
| 10 | Conditionals — if/elif/else | ✅ |
| 11 | Nested & logical conditions | ✅ |
| 12 | While loops, `break`, `continue` | ✅ |
| 13 | For loops, `range()`, `enumerate()` | ✅ |
| 14 | Nested loops & loop challenges | ✅ |
| 15 | Functions — pillars, params, return | ✅ |
| 16 | Functions — defaults, scope, conditions, loops | ✅ |
| 17 | Functions — `*args`, `**kwargs`, composition, lambdas | ✅ |
| 18 | Comprehensions | ⏳ |
| 19 | Error handling (`try` / `except`) | ⏳ |
| 20 | File handling | ⏳ |
| 21 | Modules & imports | ⏳ |
| 22 | OOP basics — classes & objects | ⏳ |
| 23 | OOP — inheritance | ⏳ |
| 24 | Working with JSON & CSV | ⏳ |
| 25 | Data cleaning mini project | ⏳ |
| 26 | Regex basics | ⏳ |
| 27 | Mini project — file/report tool | ⏳ |
| 28 | Algorithms — sorting & searching | ⏳ |
| 29 | SQL + Python integration | ⏳ |
| 30 | Capstone & reflection | ⏳ |

### Functions mastery checklist

| # | Concept | File | Status |
| :---: | :--- | :--- | :---: |
| 1 | Defining vs. calling | [Functions_tasks.py](30%20Days%20of%20python/Functions_tasks.py#L1) | ✅ |
| 2 | Parameters & arguments | [Functions_tasks.py](30%20Days%20of%20python/Functions_tasks.py#L41) | ✅ |
| 3 | Return vs. print | [Functions_tasks.py](30%20Days%20of%20python/Functions_tasks.py#L78) | ✅ |
| 4 | Default parameters | [Functions_tasks.py](30%20Days%20of%20python/Functions_tasks.py#L116) | ✅ |
| 5 | Local vs. global scope | [Functions_tasks.py](30%20Days%20of%20python/Functions_tasks.py#L151) | ✅ |
| 6 | Conditionals inside functions | [Functions_tasks.py](30%20Days%20of%20python/Functions_tasks.py#L197) | ✅ |
| 7 | Loops inside functions | [Functions_tasks.py](30%20Days%20of%20python/Functions_tasks.py#L255) | ✅ |
| 8 | `*args` | [Functions_tasks.py](30%20Days%20of%20python/Functions_tasks.py#L452) | ✅ |
| 9 | `**kwargs` | [Functions_tasks.py](30%20Days%20of%20python/Functions_tasks.py#L467) | ✅ |
| 10 | Functions calling functions | [Functions_tasks.py](30%20Days%20of%20python/Functions_tasks.py#L492) | ✅ |
| 11 | Lambda functions | [Functions_tasks.py](30%20Days%20of%20python/Functions_tasks.py#L619) | ✅ |

---

## 🔑 Key Files

| File | What it demonstrates | Lines |
| :--- | :--- | :---: |
| ⭐ [**Functions_tasks.py**](30%20Days%20of%20python/Functions_tasks.py) | The complete functions module: 11 concepts, 20+ tasks, 10 solo exercises with written reasoning for each solution | 648 |
| ⭐ [**Functions.py**](30%20Days%20of%20python/Functions.py) | Function fundamentals applied to real scenarios — currency conversion, bills, shipping, cinema tickets | 325 |
| [Conditionals 30 days of python.py](30%20Days%20of%20python/Conditionals%2030%20days%20of%20python.py) | `if` / `elif` / `else`, nesting, logical operators | 143 |
| [Loops pratice.py](30%20Days%20of%20python/Loops%20pratice.py) | `while`, `break`, `continue` with real-world examples | 212 |
| [For loops practice.py](30%20Days%20of%20python/For%20loops%20practice.py) | `for`, `range()`, `enumerate()`, nested loops | 208 |
| [List 30 days of python.py](30%20Days%20of%20python/List%2030%20days%20of%20python.py) | Every essential list method in practice | 258 |
| [Tuple 30 days of python.py](30%20Days%20of%20python/Tuple%2030%20days%20of%20python.py) | Immutability, packing, unpacking | 262 |
| [Set 30 days of python.py](30%20Days%20of%20python/Set%2030%20days%20of%20python.py) | Set algebra — union, intersection, difference | 151 |
| [Dictionaries 30 days of python.py](30%20Days%20of%20python/%20Dictionaries%2030%20days%20of%20python.py) | Dictionary access patterns and nesting | 153 |
| [Strings.py](30%20Days%20of%20python/Strings.py) | Slicing, methods, formatting | 161 |
| Task.py (local) | Data-analyst style task: cleaning a messy name field | 20 |

---

## 💻 Sample Work

Composition + lambda: sort records by a chosen field, then reuse the helpers.

```python
# --- Sorting with lambda (key= tells sorted() which value to compare) ---
Given_sales = [("Ali", 400), ("Sara", 1200), ("Omar", 750)]
sorted_sales = sorted(Given_sales, key=lambda item: item[1])
print(sorted_sales)
# [('Ali', 400), ('Omar', 750), ('Sara', 1200)]

# --- Functions calling functions: filter -> count ---
def filter_above(nums, limit):
    result = []
    for num in nums:
        if num >= limit:
            result.append(num)
    return result

def count_items(items):
    count = 0
    for item in items:
        count += 1
    return count

def count_above(nums, limit):
    return count_items(filter_above(nums, limit))

print(count_above([10, 60, 25, 80, 100], 50))   # 3
```

---

## ▶️ How to Run

```bash
# 1. Clone the repository
git clone https://github.com/arnoldk1912-collab/30-days-of-python-practice.git
cd 30-days-of-python-practice

# 2. (Optional) create and activate a virtual environment
python3 -m venv .venv
source .venv/bin/activate        # macOS / Linux
# .venv\Scripts\activate         # Windows

# 3. Run any script
python3 "30 Days of python/Functions_tasks.py"
```

No third-party dependencies — everything uses the Python standard library.

---

## 🎯 What I'm Working On Next

- [ ] List & dictionary comprehensions
- [ ] `try` / `except` error handling
- [ ] Reading and writing files (`open`, `with`, `csv`, `json`)
- [ ] Modules and imports
- [ ] OOP — classes, objects, inheritance
- [ ] Connecting Python to SQL databases (MySQL)
- [ ] First data-cleaning mini project

---

## 🤝 Connect

**Arnold Kyro** — BCA graduate · aspiring Data Analyst (SQL · Python · Excel)

[![GitHub](https://img.shields.io/badge/GitHub-arnoldk1912--collab-181717?logo=github)](https://github.com/arnoldk1912-collab)

If you're reviewing this as a recruiter or mentor: every file here is written and tested by me, and the inline comments explain the reasoning behind the code. Feedback is welcome via GitHub issues.

<p align="center"><i>Consistency beats intensity — one concept, one commit, every day.</i></p>
