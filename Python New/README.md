# ExamSeat — Exam Seating Arrangement (Case Study No. 87)

A Python program that arranges students from three branches (`CSE`, `ECE`, `ME`) in a **5 × 6 exam hall** (30 seats) such that no two students from the same branch sit next to each other (upper, lower, left, or right).

## Problem Requirements

- **Hall Size:** `5` rows × `6` columns (`30` seats total; empty seats are allowed).
- **Student Representation:** Each student is stored as a tuple `(roll_no, branch)`, e.g., `(101, "CSE")`.
- **Constraint:** No two adjacent seats (top, bottom, left, right) may hold students of the same branch.
- **Output:** Print the final 2D seating matrix and list any students who could not be seated.

## Project Structure

```text
Python New/
├── main.py                              # Core Python implementation
├── README.md                            # Project documentation
└── deliverables/
    ├── Case_Study_87_Report.docx        # Case study project report
    └── Case_Study_87_Presentation.pptx  # Case study presentation slides
```

## Implementation (`main.py`)

- `create_seats()` — Builds a `5 × 6` 2D list filled with `None` using a loop so every row is an independent list (avoiding the `[[None] * 6] * 5` shared-reference bug).
- `check_seat(seats, row, col, branch)` — Verifies that the upper, lower, left, and right neighbors (within matrix bounds) do not belong to the same branch.
- `place_students(seats, students)` — Scans seats row by row for each student, places them in the first valid empty seat, and collects any remaining students in `not_seated`.
- `display_seats(seats)` — Prints the 2D seating matrix with `EMPTY` for vacant seats and `roll_no(branch)` for occupied seats.
- `main()` — Initializes 22 students (`8 CSE`, `8 ECE`, `6 ME`), runs placement, and prints the seating matrix and unseated count.

## How to Run

```bash
python3 main.py
```

## Sample Output (22 Students)

```text
FINAL SEATING ARRANGEMENT
-------------------------------------------------------------------
| 101(CSE) | 109(ECE) | 102(CSE) | 110(ECE) | 103(CSE) | 111(ECE) |
| 112(ECE) | 104(CSE) | 113(ECE) | 105(CSE) | 114(ECE) | 106(CSE) |
| 107(CSE) | 115(ECE) | 108(CSE) | 116(ECE) | 117(ME)  | EMPTY    |
| 118(ME)  | EMPTY    | 119(ME)  | EMPTY    | EMPTY    | 120(ME)  |
| EMPTY    | 121(ME)  | EMPTY    | 122(ME)  | EMPTY    | EMPTY    |
-------------------------------------------------------------------

Total students: 22
Students seated: 22
Students not seated: 0

Students who could not be seated:
None
```
