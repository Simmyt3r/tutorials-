# DSC04: Exploratory Analysis, Honest Charts and Hypothesis Building

**Module ID:** DSC04  
**Track / level:** DSC · Data Science · L4 specialization  
**Prerequisites:** [DSC03](DSC03.md), [DSC02](DSC02.md), [DAN04](DAN04.md)  
**Outcome:** Pose answerable questions, summarize distributions, create a readable chart, check outliers/missing data and clearly separate exploration from confirmation.  
**Estimated time:** 3–5 hours including practical work  
**Access:** Free/open-source tools when locally installed; computer recommended; no cloud account necessary for the primary route.  
**Safety and ethics:** Synthetic or clearly licensed reusable data only; no actual learner/patient personal records.  
**Status:** Authored Markdown tutorial; technical and novice practical review pending  
**Last tested:** Full lesson not yet independently run with learners; software-version-dependent steps require local verification.

## 1. What you will be able to do

Pose answerable questions, summarize distributions, create a readable chart, check outliers/missing data and clearly separate exploration from confirmation.

## 2. Workflow map

~~~mermaid
flowchart LR
    Question[Practical question] --> Check[Check units missingness groups]
    Check --> Plot[Make labelled visualization]
    Plot --> Pattern[Describe pattern and alternative reasons]
    Pattern --> Hypothesis[Testable follow-up hypothesis]
~~~

**Text alternative:** flowchart LR
    Question[Practical question]  leads to  Check[Check units missingness groups]
    Check  leads to  Plot[Make labelled visualization]
    Plot  leads to  Pattern[Describe pattern and alternative reasons]
    Pattern  leads to  Hypothesis[Testable follow-up hypothesis].

## 3. Key terms

| Term | Meaning | Example |
| --- | --- | --- |
| EDA | Exploratory data analysis | inspecting data before modeling |
| Distribution | Spread and pattern of values | minutes per learner |
| Outlier | Observation unusually far from others | 300 versus mostly 20–50 |
| Hypothesis | Testable explanation or prediction | sessions change practice hours |
| Confounder | Other factor related to predictor and outcome | prior training |
| Denominator | What a fraction/count is divided by | submissions per eligible learner |

## 4. Explore the shared synthetic practice data

Reuse **practice.csv** from [DSC02](DSC02.md) and its documented deduplication rules. The five unique learners have observed minutes: 30, 45, missing, 25, 40. A category's **number of records** must not be mistaken for its real-world population.

## 5. Guided pandas exploration

~~~python
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("practice.csv")
df = df.drop_duplicates(subset="learner_id").copy()
print(df.groupby("centre")["learner_id"].count())
print(df.groupby("centre")["minutes"].agg(["count", "mean", "min", "max"]))
print("Missing durations:", df["minutes"].isna().sum())

counts = df.groupby("centre")["learner_id"].count()
ax = counts.plot(kind="bar", rot=0)
ax.set_title("Invented practice records by centre")
ax.set_xlabel("Centre")
ax.set_ylabel("Unique records")
ax.set_ylim(bottom=0)
plt.tight_layout()
plt.show()
~~~

**Expected:** East = 2 unique records, West = 3. Duration observations: East 2, West 2; both observed means are 35; one duration is missing in West. The chart shows **records in the practice file**, not population reach or program success. Avoid using unequal sample-size totals as proof that one group performs better.

## 6. Hypothesis versus evidence

Observation: both centres' observed mean minutes equal 35 in this tiny example. Possible explanations include different attendance, chance, hidden selection patterns and unmeasured reasons. **Hypothesis to test:** Among similarly recruited learners, does a structured reminder change study minutes compared with no reminder? Do not claim the example proves reminders work.

## 7. Independent exercise

Add one clearly invented record `L6,West,60,1800` (not a replacement for L5) and recalculate West's **observed mean duration** and missingness count. Say which chart would best compare individual durations, and why an ordered category bar chart of counts is different.

## 8. Answer key

Observed West durations become 30, 40, 60: mean `130/3 ≈ 43.33`; one West duration remains missing (L3). East's mean stays 35. A dot plot/strip plot can show individual numeric observations and spread; the existing bar chart represents counts. Neither identifies causal effects.

## 9. Quality checks

| Problem | Fix |
| --- | --- |
| Y-axis clipped to exaggerate bar difference | For quantity bars, start at zero |
| Units missing | Label minutes, naira or percentage explicitly |
| Missing data concealed | Report n observed/n total |
| Multiple plots tried, only dramatic one shared | Disclose exploratory comparisons and uncertainty |
| Personal data in plot | Use synthetic or approved aggregated data |

## 10. Mini-project

Make a two-chart micro-report for an invented community learning-centre dataset: record counts and observed study minutes. Add source label, sample sizes, missingness, a plausible hypothesis and what evidence would test it.

## 11. Knowledge check and answers

1. **What does EDA do?** Describes and questions data.
2. **Are exploratory hypotheses confirmed findings?** No.
3. **Why label units?** Prevent misinterpretation.
4. **What if an outlier is real?** Investigate and explain; don't delete merely for convenience.
5. **Why give n and missingness?** Readers need context for summaries.

## 12. Offline route

Draw hand-labelled bar and dot plots from the five records. Show a zero baseline and a note about missing observations.

## 14. Assessment: independent mastery

For each ordinary DSC01–DSC05 lesson, award 5 points each for (a) vocabulary and conceptual accuracy, (b) guided or honest simulated task, (c) independent different-data task, (d) checkable computations/evidence, (e) limitations and troubleshooting, and (f) privacy/accessibility/clear reporting. **Total = 30; suggested mastery = 24/30**, subject to critical ethics and evidence conditions. For **DSC-C**, use its dedicated 100-point rubric in Section 9 instead.

## 15. Recommended next step and further reading

**Prerequisites:** [DSC03](DSC03.md), [DSC02](DSC02.md), [DAN04](DAN04.md)  
**Next:** [DSC05](DSC05.md)  
**Curriculum:** [Tutorial Graph](../tutorial%20graph.md)  
**Further reading:** [Project Jupyter installation](https://jupyter.org/install), [Python venv guide](https://docs.python.org/3/tutorial/venv.html), [pandas user guide](https://pandas.pydata.org/docs/user_guide/index.html), [Matplotlib documentation](https://matplotlib.org/stable/users/index.html).

**Author verification note:** Written exercises and expected results provided; independently observed novice success, accessibility review and environment-specific execution evidence have not yet been recorded.
