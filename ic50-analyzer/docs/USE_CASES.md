# Use cases — ic50-analyzer

Fit a four-parameter Hill curve to dose-response data and estimate IC50 or EC50.

### 1. Enzyme inhibitor screen

Context: A compound series is tested at eight concentrations.

Interpretation: The fit gives comparable IC50 values across compounds.

### 2. Potency shift

Context: A mutation changes the response curve.

Interpretation: Compare IC50 and Hill slope, not just one point.

### 3. Assay quality

Context: The bottom asymptote does not reach zero.

Interpretation: A fitted bottom parameter prevents biased IC50 estimates.

### 4. Partial agonist

Context: Maximum response is below the reference.

Interpretation: The top parameter quantifies efficacy separately from potency.

## Reporting note

All results are descriptive model outputs. Attach the input values, units and
assumptions to any report. © 2026 S M Nazmuz Sakib <sakibpedia@gmail.com>.
