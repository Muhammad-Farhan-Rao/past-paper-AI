# Ground Truth Dataset

## Owner

Ali (Accountable)

Python/AI Developer (Preparation)

Mathematics Teacher (Validation)

---

# Objective

Create a trusted dataset that measures extraction and classification accuracy.

The dataset is used as the reference for evaluating AI predictions.

---

# Dataset Scope

Board:
BISE Lahore

Grade:
Class 10

Subject:
Mathematics

Number of Papers:
5

Years:
Multiple Years

---

# Required Files

Each paper must include:

- Original PDF
- Paper Year
- Board
- Session
- Subject
- Grade
- Source File Name

---

# Manual Ground Truth

Each question must be manually verified by a Mathematics teacher.

Each record includes:

- Section
- Question Number
- Sub Question
- Marks
- Question Type
- Chapter
- Topic

---

# Ambiguous Question Rules

## OR Questions

Each OR option is stored separately.

Example

Q5(a)

Q5(a) OR

Both remain traceable.

---

## Multi-page Questions

If one question continues across pages:

Store

- Start Page
- End Page

while keeping a single Question ID.

---

# Acceptance Criteria

✓ Five genuine BISE Lahore Mathematics papers

✓ Original PDFs preserved

✓ Teacher-reviewed ground truth

✓ Every AI metric compared against teacher data

✓ AI output is never used as ground truth