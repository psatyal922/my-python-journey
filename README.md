# 🐍 Python Journey

Our collaborative journey of learning Python from the basics to advanced
concepts through practical coding, independent practice, and shared
projects.

This repository is maintained by two learners. We study the same topics
together, but each learner independently writes and runs their own code
examples and exercise solutions in a separate Git branch. We review both
contributions and merge them into `main`.

## 🎯 Goals

-   Build a strong understanding of Python, from beginner to advanced.
-   Learn concepts by writing and running code.
-   Understand examples through meaningful comments and experiments.
-   Improve logical thinking and problem-solving skills.
-   Practise independently while learning collaboratively.
-   Use Git and GitHub confidently for real collaboration.
-   Build a simple Python application together at the end of the
    journey.

## 👥 Contributors

  Contributor   Branch prefix
  ------------- ---------------
  Learner 1     `learner-1/`
  Learner 2     `learner-2/`

Both contributors are learners and have equal responsibility for
studying, practising, reviewing, and contributing.

## 🧭 Learning Roadmap

We will follow the roadmap in order. Each learner should understand and
practise a topic before the team moves on.

### Phase 1 --- Python Fundamentals

1.  Python Basics and Environment Setup
2.  Variables and Data Types
3.  Operators and Expressions
4.  Conditional Statements
5.  Loops
6.  Strings
7.  Collections: Lists, Tuples, Sets, and Dictionaries

### Phase 2 --- Core Python

8.  Functions
9.  Object-Oriented Programming
10. File Handling
11. Exception Handling
12. Modules and Packages

### Phase 3 --- Intermediate Python

13. List, Dictionary, and Set Comprehensions
14. Lambda Functions
15. Iterators and Generators
16. Decorators
17. Virtual Environments and Package Management
18. Working with JSON, CSV, and APIs

### Phase 4 --- Advanced Python

19. Advanced Object-Oriented Programming
20. Context Managers
21. Type Hints
22. Async Programming
23. Testing and Debugging
24. Code Organisation and Best Practices

The roadmap may be adjusted as we learn. We will focus on understanding
and practical ability rather than rushing through topics.

## 🛠️ Tools

-   Python 3
-   Visual Studio Code
-   Git
-   GitHub

## 📁 Repository Structure

``` text
python-journey/
│
├── README.md
├── PROGRESS.md
│
├── 01-python-basics/
│   ├── examples/
│   │   ├── learner-1/
│   │   └── learner-2/
│   └── exercises/
│       ├── questions.md
│       ├── learner-1/
│       └── learner-2/
│
├── 02-functions/
│   ├── examples/
│   │   ├── learner-1/
│   │   └── learner-2/
│   └── exercises/
│       ├── questions.md
│       ├── learner-1/
│       └── learner-2/
│
├── 03-oop/
│   ├── examples/
│   │   ├── learner-1/
│   │   └── learner-2/
│   └── exercises/
│       ├── questions.md
│       ├── learner-1/
│       └── learner-2/
│
├── 04-intermediate-python/
│   ├── examples/
│   │   ├── learner-1/
│   │   └── learner-2/
│   └── exercises/
│       ├── questions.md
│       ├── learner-1/
│       └── learner-2/
│
├── 05-advanced-python/
│   ├── examples/
│   │   ├── learner-1/
│   │   └── learner-2/
│   └── exercises/
│       ├── questions.md
│       ├── learner-1/
│       └── learner-2/
│
└── projects/
    └── final-project/
```

Folders will be created as we reach each topic. We do not need to create
empty folders for the entire roadmap in advance.

## 💻 Code-First Learning Approach

**Our code examples are our notes.** We will not maintain separate
theory or notes files.

Every topic will include:

1.  **Concept examples:** Small programs demonstrating individual
    concepts.
2.  **Code comments:** Useful comments explaining important or less
    obvious parts.
3.  **Practical examples:** Programs showing how concepts are used.
4.  **Experiments:** Small changes to examples to understand how Python
    behaves.
5.  **Exercises:** Shared questions with independent solutions from both
    learners.
6.  **Challenges:** Problems that require applying what we have learned.

Example:

``` python
# Integer variable
age = 25

# String variable
name = "Alex"

# Display the values
print(name)
print(age)
```

Each learner should write their own implementation rather than copying
the other learner's code.

## 🔁 Learning Process

Every topic follows this learning cycle:

1.  **Learn:** Understand the topic and its concepts.
2.  **Code:** Follow examples and write your own programs.
3.  **Experiment:** Modify the code and observe the results.
4.  **Practise:** Both learners independently solve the same exercises.
5.  **Challenge:** Complete a problem using the concepts learned.
6.  **Review:** Compare approaches, review code, and discuss mistakes.
7.  **Complete:** Confirm that both learners understand the topic before
    moving forward.

## 🌿 Git and GitHub Collaboration Workflow

We use separate branches so both learners can work independently without
overwriting each other's work.

### Branch strategy

  Branch                Purpose
  --------------------- -------------------------------------
  `main`                Reviewed and combined learning code
  `learner-1/<topic>`   Learner 1's work for a topic
  `learner-2/<topic>`   Learner 2's work for a topic

### 1. Get the latest `main`

Before starting a new topic, each learner should run:

``` bash
git switch main
git pull origin main
```

### 2. Create your own topic branch

Learner 1:

``` bash
git switch -c learner-1/python-basics
```

Learner 2:

``` bash
git switch -c learner-2/python-basics
```

### 3. Write code independently

-   Add your programs inside your own `examples/` folder.
-   Save your exercise solutions inside your own `exercises/` folder.
-   Use clear filenames that describe what each program demonstrates.
-   Add comments where they help explain the code.
-   Do not edit or replace the other learner's files.

### 4. Commit and push your work

``` bash
git add .
git commit -m "Add Python basics examples and exercises"
git push -u origin learner-1/python-basics
```

Learner 2 should use their own branch name in the push command.

### 5. Create Pull Requests

-   Open a Pull Request from your topic branch into `main`.
-   Review the other learner's code.
-   Discuss different solutions and suggest improvements.
-   Resolve conflicts if they occur.
-   Merge both contributions after review.

### 6. Start the next topic

After both contributions are merged, update the local `main` branch and
create new branches for the next topic.

**Important:** Never force-push to `main`. Keep `main` as the shared,
reviewed version of the repository.

## 📊 Progress Tracking

We will use `PROGRESS.md` to track each learner's progress through the
roadmap.

A topic is complete when:

-   Both learners have studied the concepts.
-   Both have written and run their own code examples.
-   Both have attempted the exercises.
-   Both contributions have been reviewed and merged.
-   Both learners can explain the concepts and understand their code.

## 🏁 Final Collaborative Project

After completing the learning roadmap, we will choose and build a simple
Python application together.

The project will help us apply concepts such as:

-   Variables, conditions, and loops
-   Strings and collections
-   Functions and OOP
-   File handling and exception handling
-   Modules and packages
-   Testing and clean code practices

We will decide the project idea and requirements together when we reach
that stage.

## 📌 Current Status

-   **Status:** Learning in Progress
-   **Learning mode:** Collaborative
-   **Contributors:** 2
-   **Current phase:** Python Fundamentals
-   **Current topic:** Python Basics and Environment Setup
-   **Learning style:** Code-first, hands-on practice
-   **Final goal:** Build a Python application together

------------------------------------------------------------------------

**Learn together. Code independently. Review collaboratively. Build
together.**
