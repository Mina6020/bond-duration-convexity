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

## Research interpretation

**Working view.** Duration gives a local linear estimate, while convexity improves repricing for larger yield shocks on a plain bond.

**Evidence and calculation.** For the fictional five-year 4% coupon bond at 5% yield, a 200 basis point yield fall raises exact price about 9.31%, while a rise lowers it about 8.33%.

**Counterargument.** The symmetry of duration alone misses curvature. Callable bonds and nonparallel shifts require a different model.

**Decision and monitoring.** Use exact repricing and key-rate exposures when shocks are large or the curve moves unevenly.
