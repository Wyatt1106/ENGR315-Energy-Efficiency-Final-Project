# Presentation Speaking Script

Target: 5 minutes 30 seconds. Rehearse at a comfortable pace. Speaker assignments are suggestions, not a record of who authored each analysis. The reference slide does not need narration.

## Slide 1: How Building Design Affects Energy Efficiency

**Suggested speaker: Wyatt. Time: 0:00-0:20.**

We are the Energizing Engineers: Wyatt Price, Bryson Vaughan, and Luke Cianciotti. Our project looks at how building design relates to heating and cooling requirements. We used Python to answer three questions, and we will demonstrate how our code generates the results.

## Slide 2: Why building design matters

**Suggested speaker: Wyatt. Time: 0:20-0:55.**

We chose this topic because engineers make decisions about a building's geometry, windows, and orientation, and those decisions can affect its energy requirements. Our source is the UCI Energy Efficiency dataset by Tsanas and Xifara. The researchers simulated 768 configurations using twelve basic building shapes in Ecotect. There are eight design inputs and two outputs, heating and cooling load. All 768 rows passed our checks. These are simulation results, so we do not treat them as measured utility bills.

## Slide 3: Three questions and the methods we used

**Suggested speaker: Wyatt. Time: 0:55-1:40.**

Our first question asks how height relates to heating load when we also consider surface area. We used group statistics and examined surface-area trends within each height group. We also report the exploratory Welch test proposed earlier, with an important independence limitation. Our second question compares glazing and orientation against cooling load. We calculate means and fit a separate line for each orientation. Our third question examines the relationship between the two loads using correlation, a fitted line, R-squared, RMSE, and residuals. Questions two and three both use data fitting.

## Slide 4: The code follows the same analysis steps

**Suggested speaker: Bryson. Time: 1:40-2:25.**

Our scripts share a data loader that checks the expected columns, numeric values, and duplicate configurations. For question one, the code forms the two height groups and uses equal_var=False for the exploratory Welch test. For question two, it loops over the orientation groups and fits cooling load against glazing. The displayed call returns the metrics together with fitted values and residuals. For question three, SciPy returns the slope, intercept, and correlation, while NumPy calculates RMSE from the residuals. A single run_all command executes all three scripts and saves their outputs.

## Slide 5: Height groups differ, but geometry is confounded

**Suggested speaker: Bryson. Time: 2:25-3:15.**

For question one, mean heating load is 13.34 in the lower-height group and 31.28 in the higher-height group. That is a difference of 17.94 dataset load units. The chart shows positive surface-area trends within both groups. But the ranges do not overlap: the higher-height designs all have smaller surface areas than the lower-height designs. That prevents a comparison at the same surface area. The exploratory t-test gives a very small p-value, but related simulated designs and confounding limit its interpretation. We can describe the observed group difference, but we cannot say height alone caused it.

## Slide 6: More glazing raises average cooling load

**Suggested speaker: Bryson. Time: 3:15-4:05.**

For question two, the lines show average cooling load at each glazing level for the four orientation codes. Every orientation rises as glazing increases. From zero glazing to a fraction of 0.40, the average increase ranges from 6.54 to 7.98 load units. Orientation differences at a fixed glazing level are smaller, from about 0.44 to 1.76 units. However, the individual fits have R-squared values of only 3.73 to 5.01 percent. The average trend is clear, but glazing alone is a weak predictor across mixed designs. We did not establish a significant interaction between orientation and glazing.

## Slide 7: Heating and cooling loads rise together

**Suggested speaker: Luke. Time: 4:05-4:50.**

For question three, the correlation is about 0.976, which shows a strong positive relationship. The fitted equation predicts cooling load as 0.920068 times heating load plus 4.063630. Its R-squared is 0.952306, so the line describes about 95.23 percent of the variation in this dataset. RMSE is about 2.08 load units. The residual plot still shows structure, so the relationship is not perfectly linear. Also, we calculated these errors on the same data used to fit the line. They do not show prediction accuracy for new buildings or establish causation.

## Slide 8: What we learned from the three questions

**Suggested speaker: Luke. Time: 4:50-5:30.**

Our expected positive relationships generally appear, but the strength of the evidence differs. The height comparison is limited by geometry. Glazing increases average cooling requirements, yet it explains little individual variation by itself. The two loads have the strongest linear association in our analyses. A useful lesson is to check both averages and residuals before making a conclusion. To go further, we would want comparable designs with overlapping surface areas, measured building data, and independent validation. We will now show our repository and run the code that produces these results.

Before presenting, each member should run the code, understand the figures, and adjust the wording to match their own voice. Do not read the source citations aloud.
