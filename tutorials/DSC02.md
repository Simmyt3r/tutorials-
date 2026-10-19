# DSC02: Cleaning Tables with pandas and Missing-Value Decisions

**Module ID:** DSC02  
**Track / level:** DSC · Data Science · L4 specialization  
**Prerequisites:** [DSC01](DSC01.md), [F04](F04.md), [DAN02](DAN02.md)  
**Outcome:** Load a synthetic CSV, detect duplicate keys/missing values, document imputation, group records and verify results.  
**Estimated time:** 3–5 hours including practical work  
**Access:** Free/open-source tools when locally installed; computer recommended; no cloud account necessary for the primary route.  
**Safety and ethics:** Synthetic or clearly licensed reusable data only; no actual learner/patient personal records.  
**Status:** Authored Markdown tutorial; technical and novice practical review pending  
**Last tested:** Full lesson not yet independently run with learners; software-version-dependent steps require local verification.

## 1. What you will be able to do

Load a synthetic CSV, detect duplicate keys/missing values, document imputation, group records and verify results.

## 2. Workflow map

~~~mermaid
flowchart LR
    Raw[Raw CSV] --> Profile[Inspect types keys and gaps]
    Profile --> Plan[Choose documented cleaning rules]
    Plan --> Clean[Clean working copy]
    Clean --> Validate[Validate counts and totals]
    Validate --> Report[Report including missingness]
~~~

**Text alternative:** flowchart LR
    Raw[Raw CSV]  leads to  Profile[Inspect types keys and gaps]
    Profile  leads to  Plan[Choose documented cleaning rules]
    Plan  leads to  Clean[Clean working copy]
    Clean  leads to  Validate[Validate counts and totals]
    Validate  leads to  Report[Report including missingness].

## 3. Key terms

| Term | Meaning | Example |
| --- | --- | --- |
| DataFrame | pandas table of rows and columns | survey rows |
| Missing value | Unknown or unrecorded field | blank minutes |
| Duplicate key | Repeated record identifier | L4 twice |
| Imputation | Replacing a missing measurement under an assumption | median minutes |
| Groupby | Aggregate records by a category | mean by centre |

## 4. Practice data (invented)

Create **`practice.csv`** exactly as follows (UTF-8 text):

~~~csv
learner_id,centre,minutes,fee_naira
L1,West,30,1000
L2,East,45,1500
L3,West,,900
L4,East,25,700
L4,East,25,700
L5,West,40,
~~~

There are **six source rows** but **five unique learner IDs**. One session duration is missing; one fee is missing. A blank fee does **not** mean zero.

## 5. Guided pandas notebook

Install pandas as shown in [DSC01](DSC01.md) and run:

~~~python
import pandas as pd

raw = pd.read_csv("practice.csv")
print("Source rows:", len(raw))
print("Duplicate IDs:", raw["learner_id"].duplicated().sum())
print(raw.isna().sum())

clean = raw.drop_duplicates(subset=["learner_id"]).copy()
observed_median = clean["minutes"].median()
clean["minutes_filled"] = clean["minutes"].fillna(observed_median)
clean["minutes_was_missing"] = clean["minutes"].isna()
summary = clean.groupby("centre").agg(
    learners=("learner_id", "count"),
    avg_minutes=("minutes_filled", "mean"),
    missing_minutes=("minutes_was_missing", "sum"),
)
print(summary)
print("Known fees only:", clean["fee_naira"].sum())
~~~

**Expected checks:** source rows = 6; duplicate IDs = 1; cleaned rows = 5; median observed minutes = 35; West learners = 3, East learners = 2; both centre means = 35 minutes **after** filling one missing value; known fees total = ₦4,100 (one fee still unknown). Verify values independently by hand.

**Important:** Filling a missing duration with the median is a teaching assumption, not a factual recovery. Preserve an indicator and keep the original value. Duplicated IDs must be investigated in real research before arbitrarily keeping one record.

## 6. Guided extension: sensitivity

Repeat calculations using only original observed minutes rather than filled minutes, and compare number of valid observations. Here West observed mean is (30+40)/2 = 35; East observed mean is (45+25)/2 = 35. Equal means **do not** establish equal distributions, effort or program quality.

## 7. Independent exercise

Use a second fictional file:

~~~csv
id,area,hours
A,North,2
B,South,3
C,North,
C,North,
D,South,5
~~~

Count source rows, unique IDs, missing hours after duplicate removal, observed median, and mean for South.

## 8. Answer key

Source rows = 5; unique IDs = 4; missing hours among unique IDs = 1; observed hours = [2,3,5], median = 3; South mean = (3+5)/2 = **4** hours. Mark any imputed value as estimated.

## 9. Troubleshooting

| Problem | Action |
| --- | --- |
| `FileNotFoundError` | Check notebook working folder and file name |
| Numbers load as strings | Inspect CSV separators, quotes and data types |
| Missing fees treated as zero | Preserve missingness; use known-value totals with a disclaimer |
| Unexpected duplicate IDs | Inspect for real repeated events versus accidental copies |
| Category spelling differs | Standardize only with justified source evidence |

## 10. Mini-project

Create a 100-word data-quality report for a fictional campus service dataset. Include missingness, duplicate policy, two numeric checks and a caveat about representativeness.

## 11. Self-check and answers

1. **Why profile before cleaning?** To document what was wrong.
2. **Does median imputation recover a true value?** No, it is an assumption.
3. **Why track source row count?** To detect drops/duplicates.
4. **What is a group mean?** Sum of observed/grouped values divided by count as defined.
5. **What makes data cleaning reproducible?** Same inputs, documented rules, ordered code, verified checks.

## 12. Paper alternative

Use the six-row printed table, cross out the exact repeated L4 row, mark blanks as missing, and compute the same checks.

## 14. Assessment: independent mastery

For each ordinary DSC01–DSC05 lesson, award 5 points each for (a) vocabulary and conceptual accuracy, (b) guided or honest simulated task, (c) independent different-data task, (d) checkable computations/evidence, (e) limitations and troubleshooting, and (f) privacy/accessibility/clear reporting. **Total = 30; suggested mastery = 24/30**, subject to critical ethics and evidence conditions. For **DSC-C**, use its dedicated 100-point rubric in Section 9 instead.

## 15. Recommended next step and further reading

**Prerequisites:** [DSC01](DSC01.md), [F04](F04.md), [DAN02](DAN02.md)  
**Next:** [DSC03](DSC03.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)  
**Further reading:** [Project Jupyter installation](https://jupyter.org/install), [Python venv guide](https://docs.python.org/3/tutorial/venv.html), [pandas user guide](https://pandas.pydata.org/docs/user_guide/index.html), [Matplotlib documentation](https://matplotlib.org/stable/users/index.html).

**Author verification note:** Written exercises and expected results provided; independently observed novice success, accessibility review and environment-specific execution evidence have not yet been recorded.
