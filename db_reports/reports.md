# MathAPI Database — Project & Content Report

## Overview

This report describes the current MathAPI database archive. All counts and distributions were recalculated from the attached JSON files; the earlier report files were used only as a layout/reference and were not treated as the source of truth.

MathAPI is a structured mathematics content database organized into 12 topic areas. Each topic contains five JSON resources: explanations, formulae, worked examples, questions and sources. The root `topics.json` file stores the topic catalogue and metadata.

## Database at a glance

| Metric | Total |
|---|---:|
| Topics | 12 |
| Topic-level JSON files | 60 |
| JSON files including root metadata | 61 |
| Explanation sections | 129 |
| Approximate explanation words | 18,943 |
| Formula records | 276 |
| Worked examples | 60 |
| Questions | 582 |
| Source entries | 52 |
| Unique source URLs | 52 |
| Subtopics | 145 |
| Prerequisite entries | 55 |
| Related-topic entries | 58 |

## Topic catalogue

| # | Topic | Branch | Explanation sections | Words (approx.) | Formulae | Examples | Questions | Sources | Beginner | Intermediate | Advanced |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 01 | Number System (`01_number_system`) | Number Theory | 15 | 2,426 | 26 | 5 | 34 | 5 | 11 | 13 | 10 |
| 02 | Polynomials (`02_polynomials`) | Algebra | 11 | 1,735 | 21 | 5 | 39 | 6 | 13 | 18 | 8 |
| 03 | System Of Lines (`03_system_of_lines`) | Algebra | 9 | 1,280 | 14 | 5 | 35 | 4 | 10 | 15 | 10 |
| 04 | Quadratic Equations (`04_quadratic_equations`) | Algebra | 8 | 1,166 | 13 | 5 | 49 | 4 | 21 | 16 | 12 |
| 05 | Arithmetic Progression (`05_arithmetic_progression`) | Algebra | 8 | 1,162 | 14 | 5 | 70 | 5 | 27 | 18 | 25 |
| 06 | Coordinate Geometry (`06_coordinate_geometry`) | Coordinate Geometry | 10 | 1,335 | 16 | 5 | 45 | 4 | 17 | 13 | 15 |
| 07 | Triangles (`07_triangles`) | Geometry | 13 | 2,327 | 22 | 5 | 48 | 5 | 18 | 4 | 26 |
| 08 | Circles (`08_circles`) | Geometry | 14 | 1,982 | 20 | 5 | 48 | 4 | 9 | 9 | 30 |
| 09 | Trigonometry (`09_trigonometry`) | Trigonometry | 8 | 1,234 | 19 | 5 | 50 | 5 | 17 | 15 | 18 |
| 10 | Applications Of Trigonometry (`10_applications_of_trigonometry`) | Trigonometry | 9 | 1,350 | 14 | 5 | 32 | 2 | 8 | 22 | 2 |
| 11 | Mensuration (`11_mensuration`) | Geometry | 8 | 1,269 | 56 | 5 | 66 | 4 | 25 | 17 | 24 |
| 12 | Applied Mathematics (`12_applied_mathematics`) | Applied Mathematics | 16 | 1,677 | 41 | 5 | 66 | 4 | 41 | 22 | 3 |

## Topic coverage

### 01. Number System

- **Topic ID:** `01_number_system`
- **Branch:** Number Theory
- **Topic difficulty:** Intermediate
- **Content inventory:** 15 explanation sections; 2,426 approximate explanation words; 26 formula records; 5 worked examples; 34 questions; 5 sources.
- **Question difficulty:** Beginner 11; Intermediate 13; Advanced 10.
- **Subtopics (15):** Natural Numbers; Whole Numbers; Integers; Rational Numbers; Irrational Numbers; Real Numbers; Properties of Real Numbers; Decimal Expansions of Real Numbers; Prime and Composite Numbers; Divisibility Rules; Euclid's Division Lemma; HCF and LCM; Fundamental Theorem of Arithmetic; Laws of Exponents; Surds and Radicals
- **Prerequisites (3):** Understanding of Numbers; Operations on Numbers; Fractions and Decimals
- **Related topics (5):** Complex Numbers; Divisibility and Prime Numbers; Modular Arithmetic; Congruences; Diophantine Equations

### 02. Polynomials

- **Topic ID:** `02_polynomials`
- **Branch:** Algebra
- **Topic difficulty:** Intermediate
- **Content inventory:** 11 explanation sections; 1,735 approximate explanation words; 21 formula records; 5 worked examples; 39 questions; 6 sources.
- **Question difficulty:** Beginner 13; Intermediate 18; Advanced 8.
- **Subtopics (16):** Introduction to Polynomials; Types of Polynomials; Degree of a Polynomial; Quadratic Polynomials; Cubic Polynomials; Higher-Degree Polynomials; Zeroes of a Polynomial; Geometrical Representation of Zeroes; Relationship Between Zeroes and Coefficients; Algebraic Identities; Factorisation of Polynomials; Rational Root Theorem; Remainder Theorem; Factor Theorem; Division Algorithm for Polynomials; Synthetic Division Method
- **Prerequisites (5):** Algebraic Expressions; Basic Algebraic Identities; Basic Factorisation; Linear Equations in One Variable; Laws of Exponents
- **Related topics (5):** Polynomial Equations; Remainder Theorem; Factor Theorem; Complex Roots of Polynomials; Higher-Degree Equations

### 03. System Of Lines

- **Topic ID:** `03_system_of_lines`
- **Branch:** Algebra
- **Topic difficulty:** Intermediate
- **Content inventory:** 9 explanation sections; 1,280 approximate explanation words; 14 formula records; 5 worked examples; 35 questions; 4 sources.
- **Question difficulty:** Beginner 10; Intermediate 15; Advanced 10.
- **Subtopics (12):** Introduction to Linear Equations in Two Variables; Graphical Representation of Linear Equations; Pair of Linear Equations in Two Variables; Graphical Method; Consistent and Inconsistent Systems; Dependent and Independent Equations; Conditions for Number of Solutions; Substitution Method; Elimination Method; Cross-Multiplication Method; Word Problems on Linear Equations; Applications of Linear Equations
- **Prerequisites (3):** Linear Equations in One Variable; Algebraic Expressions; Basics of Cartesian Coordinate System
- **Related topics (5):** Systems of Linear Equations in Three Variables; Matrices; Determinants; Linear Algebra; Systems of Nonlinear Equations

### 04. Quadratic Equations

- **Topic ID:** `04_quadratic_equations`
- **Branch:** Algebra
- **Topic difficulty:** Intermediate
- **Content inventory:** 8 explanation sections; 1,166 approximate explanation words; 13 formula records; 5 worked examples; 49 questions; 4 sources.
- **Question difficulty:** Beginner 21; Intermediate 16; Advanced 12.
- **Subtopics (12):** Introduction to Quadratic Equations; Standard Form of Quadratic Equations; Roots and Zeroes of Quadratic Equations; Factorisation Method; Completing the Square Method; Quadratic Formula; Discriminant; Nature of Roots; Relationship Between Roots and Coefficients; Formation of Quadratic Equations; Word Problems on Quadratic Equations; Applications of Quadratic Equations
- **Prerequisites (5):** Algebraic Expressions; Factorisation; Algebraic Identities; Linear Equations in One Variable; Polynomials
- **Related topics (5):** Complex Numbers; Polynomial Equations; Nature of Roots; Relations Between Roots and Coefficients; Higher-Degree Equations

### 05. Arithmetic Progression

- **Topic ID:** `05_arithmetic_progression`
- **Branch:** Algebra
- **Topic difficulty:** Intermediate
- **Content inventory:** 8 explanation sections; 1,162 approximate explanation words; 14 formula records; 5 worked examples; 70 questions; 5 sources.
- **Question difficulty:** Beginner 27; Intermediate 18; Advanced 25.
- **Subtopics (15):** Introduction to Sequences; Introduction to Arithmetic Progression; Common Difference; General Term of an AP; Finding the Number of Terms; Middle Term of an AP; Finding Missing Terms; Arithmetic Mean; Inserting Arithmetic Means; Properties of Arithmetic Progressions; nth Term as a Linear Function; Sum of First n Terms of an AP; Sum of n Terms as a Quadratic Function; Word Problems on AP; Applications of Arithmetic Progressions
- **Prerequisites (5):** Number Patterns; Sequences; Basic Algebra; Linear Equations; Summation of Natural Numbers
- **Related topics (5):** Geometric Progression; Harmonic Progression; Arithmetic-Geometric Progression; Infinite Series; Sequences and Series

### 06. Coordinate Geometry

- **Topic ID:** `06_coordinate_geometry`
- **Branch:** Coordinate Geometry
- **Topic difficulty:** Intermediate
- **Content inventory:** 10 explanation sections; 1,335 approximate explanation words; 16 formula records; 5 worked examples; 45 questions; 4 sources.
- **Question difficulty:** Beginner 17; Intermediate 13; Advanced 15.
- **Subtopics (14):** Introduction to Coordinate Geometry; Cartesian Coordinate System; X-axis and Y-axis; Quadrants; Coordinates of a Point; Distance Formula; Midpoint Formula; Section Formula; Internal and External Division of a Line Segment; Collinearity of Points; Area of a Triangle Using Coordinates; Centroid of a Triangle; Slope of a Line; Equation of a Straight Line
- **Prerequisites (6):** Cartesian Coordinate System; Coordinate Axes; Plotting Points; Distance Between Two Points; Basic Geometry; Algebraic Expressions
- **Related topics (7):** Straight Lines; Circles in Coordinate Geometry; Conic Sections; Parabola; Ellipse; Hyperbola; Three-Dimensional Geometry

### 07. Triangles

- **Topic ID:** `07_triangles`
- **Branch:** Geometry
- **Topic difficulty:** Intermediate
- **Content inventory:** 13 explanation sections; 2,327 approximate explanation words; 22 formula records; 5 worked examples; 48 questions; 5 sources.
- **Question difficulty:** Beginner 18; Intermediate 4; Advanced 26.
- **Subtopics (13):** Introduction to Triangles; Types of Triangles; Angle Sum Property; Exterior Angle Property; Congruence of Triangles; Triangle Inequality; Midpoint Theorem; Similarity of Triangles; Thales' Theorem; Pythagorean Theorem; Areas of Similar Triangles; Perimeter and Area Ratios; Median and Altitude Properties
- **Prerequisites (3):** Basic Geometrical Concepts; Lines and Angles Properties; Properties of Quadrilaterals
- **Related topics (3):** Advanced Euclidean Geometry; Trigonometry Foundations; Advanced Theorems

### 08. Circles

- **Topic ID:** `08_circles`
- **Branch:** Geometry
- **Topic difficulty:** Intermediate
- **Content inventory:** 14 explanation sections; 1,982 approximate explanation words; 20 formula records; 5 worked examples; 48 questions; 4 sources.
- **Question difficulty:** Beginner 9; Intermediate 9; Advanced 30.
- **Subtopics (14):** Introduction to Circles; Basic Terminology of Circles; Chords and Their Properties; Equal Chords, Equal Angles and Equal Distances; Perpendicular from Centre to Chord; Angle Subtended by an Arc; Angles in the Same Segment; Angle in a Semicircle; Cyclic Quadrilaterals; Tangents to a Circle; Radius-Tangent Perpendicularity; Tangents from an External Point; Alternate Segment Theorem; Power of a Point
- **Prerequisites (5):** Basic Geometrical Concepts; Angles and Their Properties; Properties of Triangles; Properties of Quadrilaterals; Basic Circle Terminology
- **Related topics (3):** Advanced Circle Geometry; Conic Sections; Coordinate Geometry of Circles

### 09. Trigonometry

- **Topic ID:** `09_trigonometry`
- **Branch:** Trigonometry
- **Topic difficulty:** Intermediate
- **Content inventory:** 8 explanation sections; 1,234 approximate explanation words; 19 formula records; 5 worked examples; 50 questions; 5 sources.
- **Question difficulty:** Beginner 17; Intermediate 15; Advanced 18.
- **Subtopics (5):** Introduction to Trigonometry; Trigonometric Ratios; Trigonometric Ratios of Standard Angles; Trigonometric Ratios of Complementary Angles; Pythagorean Trigonometric Identities
- **Prerequisites (5):** Right-Angled Triangles; Pythagorean Theorem; Similarity of Triangles; Ratios and Proportions; Basic Algebra
- **Related topics (5):** Higher Trigonometric Identities; Trigonometric Functions; Trigonometric Equations; Inverse Trigonometric Functions; Trigonometric Graphs

### 10. Applications Of Trigonometry

- **Topic ID:** `10_applications_of_trigonometry`
- **Branch:** Trigonometry
- **Topic difficulty:** Intermediate
- **Content inventory:** 9 explanation sections; 1,350 approximate explanation words; 14 formula records; 5 worked examples; 32 questions; 2 sources.
- **Question difficulty:** Beginner 8; Intermediate 22; Advanced 2.
- **Subtopics (7):** Applications of Trigonometry; Line of Sight; Angle of Elevation; Angle of Depression; Heights and Distances; Applications in Geometry; Real-Life Applications of Trigonometry
- **Prerequisites (5):** Trigonometric Ratios and Standard Values; Pythagorean Theorem; Similarity of Triangles; Properties of Right-Angled Triangles; Basic Geometry
- **Related topics (2):** Vectors; Three-Dimensional Geometry

### 11. Mensuration

- **Topic ID:** `11_mensuration`
- **Branch:** Geometry
- **Topic difficulty:** Intermediate
- **Content inventory:** 8 explanation sections; 1,269 approximate explanation words; 56 formula records; 5 worked examples; 66 questions; 4 sources.
- **Question difficulty:** Beginner 25; Intermediate 17; Advanced 24.
- **Subtopics (8):** Introduction to 2D Figures; Quadrilaterals Mensuration; Triangle Mensuration; Circles Mensuration: Sectors and Segments; Introduction to 3D Figures; Common 3D Figures; Volume, TSA and CSA; Combination and Conversion of Solids
- **Prerequisites (5):** Perimeter and Area; Properties of 2D Shapes; Area of Triangles; Area and Circumference of Circles; Basic Geometrical Solids
- **Related topics (5):** Advanced Surface Areas and Volumes; Three-Dimensional Geometry; Surface Area and Volume of Cones and Spheres; Applications of Integration; Volumes of Revolution

### 12. Applied Mathematics

- **Topic ID:** `12_applied_mathematics`
- **Branch:** Applied Mathematics
- **Topic difficulty:** Intermediate
- **Content inventory:** 16 explanation sections; 1,677 approximate explanation words; 41 formula records; 5 worked examples; 66 questions; 4 sources.
- **Question difficulty:** Beginner 41; Intermediate 22; Advanced 3.
- **Subtopics (14):** Introduction to Statistics; Collection and Classification of Data; Grouped and Ungrouped Data; Frequency Distribution; Mean; Median; Mode; Cumulative Frequency; Ogive; Introduction to Probability; Classical Probability; Experimental Probability; Complementary Events; Probability of Compound Events
- **Prerequisites (5):** Data Handling; Frequency Distribution; Basics of Mean, Median and Mode; Basic Probability; Fractions and Percentages
- **Related topics (8):** Permutations and Combinations; Conditional Probability; Bayes' Theorem; Random Variables; Probability Distributions; Binomial Distribution; Normal Distribution; Advanced Statistical Analysis

## Question-bank profile

### Difficulty distribution

| Difficulty | Questions | Share |
|---|---:|---:|
| Beginner | 217 | 37.29% |
| Intermediate | 182 | 31.27% |
| Advanced | 183 | 31.44% |

### Question-type tags

| Question type | Tag count |
|---|---:|
| Numerical | 445 |
| Higher Order Thinking Skills | 237 |
| Conceptual | 155 |
| Word Problem | 128 |
| To Prove | 57 |
| Case Based | 10 |

> Question-type totals are tag counts and can overlap because a question may have multiple type labels.

### Correct-answer position distribution

| Option position | Questions | Share |
|---|---:|---:|
| A | 146 | 25.09% |
| B | 142 | 24.40% |
| C | 151 | 25.95% |
| D | 143 | 24.57% |

### Expected time limits

The archive uses both abbreviated and full-word labels (for example, `2 min` and `2 minutes`). The normalized distribution below combines equivalent labels without changing the database.

| Normalized time limit | Questions |
|---|---:|
| 1 minute | 11 |
| 2 minutes | 89 |
| 3 minutes | 329 |
| 4 minutes | 98 |
| 5 minutes | 34 |
| 6 minutes | 16 |
| 7 minutes | 4 |
| 8 minutes | 1 |

### Longest same-answer run by topic

| Topic ID | Longest consecutive run |
|---|---:|
| `01_number_system` | 2 |
| `02_polynomials` | 2 |
| `03_system_of_lines` | 2 |
| `04_quadratic_equations` | 2 |
| `05_arithmetic_progression` | 2 |
| `06_coordinate_geometry` | 2 |
| `07_triangles` | 1 |
| `08_circles` | 2 |
| `09_trigonometry` | 2 |
| `10_applications_of_trigonometry` | 2 |
| `11_mensuration` | 3 |
| `12_applied_mathematics` | 2 |

## Learning sources

The database contains **52 source entries** across **52 unique URLs**.

### Source type

| Source type | Entries |
|---|---:|
| Website | 29 |
| YouTube | 23 |

### Source domains

| Domain | Entries |
|---|---:|
| `youtu.be` | 23 |
| `geeksforgeeks.org` | 18 |
| `en.wikipedia.org` | 7 |
| `flexbooks.ck12.org` | 2 |
| `desmos.com` | 1 |
| `khanacademy.org` | 1 |

## Database structure

Each topic directory uses the same five-file organization:

```text
<topic_id>/
├── explanations.json
├── formulae.json
├── examples.json
├── questions.json
└── sources.json
```

The root `topics.json` catalogue defines topic IDs, topic names, branches, difficulty levels, prerequisites, related topics and subtopics.

## Structural validation

| Check | Result |
|---|---:|
| JSON files successfully parsed | 61 / 61 |
| Topic folders with all five expected JSON files | 12 / 12 |
| Questions with non-empty prompt | 582 / 582 |
| Questions with exactly four non-empty A–D options | 582 / 582 |
| Questions with a valid A–D answer label | 582 / 582 |
| Questions whose topic_id matches their folder | 582 / 582 |
| Duplicate normalized question prompts | 0 |
| Source entries with valid URL structure | 52 / 52 |
| `$$` delimiter occurrences | 0 |
| Strings with unbalanced single-dollar delimiters | 0 |

### Structural audit notes

- The archive contains 61 JSON files: 60 topic-level files and one root metadata file.
- All 12 topic folders contain the five expected JSON resources.
- All 582 question records have non-empty prompts, exactly four non-empty options, valid answer labels and matching topic IDs.
- No duplicate question prompts were found after whitespace and case normalization.
- No double-dollar delimiters (`$$`) were found in the checked topic JSON text. No checked string had an odd number of unescaped single-dollar delimiters.
- All 582 questions currently have empty `solution_sources` arrays, so no per-question solution-source links are attached in this archive.

## Report scope and limitations

- Explanation word counts are approximate text counts from the explanation JSON content.
- Question-type totals are overlapping tag counts, not mutually exclusive categories.
- Structural validation checks prompt/options/answer-field completeness and metadata consistency. It does **not** certify that every mathematical question or answer key has been independently re-solved.
- Source validation checks URL structure and domain extraction; it does not establish that every external page is currently reachable or that its content still matches the topic.
- This report does not modify the source database.

---

*MathAPI — Mathematics knowledge organized into a structured, topic-wise JSON database.*
