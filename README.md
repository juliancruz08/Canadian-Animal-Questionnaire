# Canadian-Animal-Questionnaire (COMP 1110)

This project details our branching Python personality quiz that matches a user to one of 8 Canadian animals using three question types and a normalized `0%–100%` score.

## Team Contributions & Each of the Functions we've made

### Julian Cruz (`QUESTION SET 3 Julian` & `mainproject.py`)
1. `ask_favourite_question(question_text, weighted_options)` — Shuffles the 4 weighted choices, validates `1–4` input in a `while` loop, and returns the selected points.
2. `run_favourites_section()` — Asks Subset A, uses `if/elif/else` branching to skip or ask Subsets B and C, and returns `(earned, min_possible, max_possible)`.
3. `main()` — Runs all 3 sections in a replayable loop and passes their scores into `calculate_total_score()`.

### Methmini Yashodara (`Question set 1 Methmini`)
1. `get_points(question, reverse=False)` — Validates `True`/`False` input and returns `2` or `1` (flipped when `reverse=True`).
2. `run_true_false_section()` — Asks the first 3 questions, branches into `moderately_social`/`extroverted` based on the score, and returns `(total_points, minimum_points, maximum_points)`.

### Jason Tajan (`Question Set 2 Jason`)
1. `ask_question(question, question_type, reverse=False)` — Prints the 1–4 Agreement or Likelihood scale, validates input, and returns `1–4` (flipped when `reverse=True`).
2. `run_likert_section()` — Asks Subset A, uses nested `if` branching to unlock Subsets B and C, and returns `(total_points, min_possible, max_possible)`.

### Yaqiong Su (`Su's calculations section`)
1. `get_animal_result(percentage)` — Loops through `ANIMAL_RESULTS` to match the percentage to a Canadian animal and its flavour text.
2. `calculate_total_score(tf_result, likert_result, favourite_result)` — Sums all 3 section tuples, calculates the normalized percentage, and prints the final animal result.
