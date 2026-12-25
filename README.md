# Bond duration and convexity

**Investment research · Illustrative model**

## Research question
How does convexity change a duration-only estimate?

## Visual analysis
![Scenario analysis](scenario-chart.svg)

## Method
Reprice annual bond cash flows at each yield. Compare exact price changes with duration and convexity approximations. The calculation and assumptions are in [model.py](model.py). Run `python3 model.py` to print the scenario values.

## Interpretation
Compare the scenarios to identify the sensitivity of the result to the stated assumptions. Values are illustrative and do not represent investment performance.

## Limitations
Annual coupons, flat yield and no default or embedded options. This educational example is not investment advice.
