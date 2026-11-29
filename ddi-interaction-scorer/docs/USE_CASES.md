# Use cases — ddi-interaction-scorer

Score drug-drug interaction risk from inhibitor potency, exposure and induction signals.

### 1. Early triage

Context: A hit inhibits CYP3A4 in vitro.

Interpretation: The ratio indicates whether a follow-up assay is needed.

### 2. Multiple enzymes

Context: Several CYPs are inhibited.

Interpretation: Scores are computed per enzyme and ranked.

### 3. Induction signals

Context: A compound increases enzyme expression.

Interpretation: An induction flag raises the risk category.

### 4. Study design

Context: A clinical DDI study is being planned.

Interpretation: The score supports choosing which probe substrate to test.

## Reporting note

All results are descriptive model outputs. Attach the input values, units and
assumptions to any report. © 2026 S M Nazmuz Sakib <sakibpedia@gmail.com>.
