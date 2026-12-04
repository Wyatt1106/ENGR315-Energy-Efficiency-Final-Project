# How Building Design Affects Energy Efficiency

**JMU ENGR 315 | The Energizing Engineers**  
**Team:** Wyatt Price, Bryson Vaughan, Luke Cianciotti

## Objective and Motivation

We wanted to understand how building design relates to heating and cooling requirements. Engineers choose building geometry, window area, and orientation, so we investigated relationships that could help them evaluate energy performance. Our conclusions apply to the simulated designs in this dataset.

## Dataset and Context

We used the Energy Efficiency dataset by Athanasios Tsanas and Angeliki Xifara, available from the [UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/242/energy+efficiency). Ecotect simulations of 12 basic building shapes produced 768 configurations. The file contains eight design inputs and two outputs. These are simulations, rather than measured annual utility bills.

| Column | Variable |
|---|---|
| X1 | Relative compactness |
| X2 | Surface area |
| X3 | Wall area |
| X4 | Roof area |
| X5 | Overall height |
| X6 | Orientation category code |
| X7 | Glazing area fraction |
| X8 | Glazing area distribution |
| Y1 | Heating load |
| Y2 | Cooling load |

We retain the original category codes for orientation. The UCI variable table leaves physical units unspecified, so load and geometric axes use dataset units. We do not assume that the loads represent annual energy consumption.

## Research Questions

1. **How does overall building height affect heating load when considering the building's surface area?** Expected answer: height-group statistics and surface-area trends within each height group.
2. **How does glazing affect cooling load across different building orientations?** Expected answer: mean cooling loads and separate fitted equations for each orientation.
3. **What relationship exists between heating load and cooling load?** Expected answer: correlation, a fitted equation, R-squared, and prediction errors.

## Run the Project

Keep the folder structure from this repository. Install Python 3 and open a terminal in the repository folder:

```bash
python -m pip install -r requirements.txt
python run_all.py
```

On Windows, use `py` instead of `python` if needed. To run one question:

```bash
python question1_analysis.py
python question2_analysis.py
python question3_analysis.py
```

The programs locate `data/ENB2012_data.xlsx` relative to the scripts. No personal computer paths or network downloads are required. Figures save automatically in `results`; open the PNG files to view them. Question 3 also supports `python question3_analysis.py --show`.

## Implementation Details

### Data Checks and Tools

`analysis_common.py` reads the spreadsheet using pandas and openpyxl, verifies the ten expected headers, removes completely empty spreadsheet padding, and checks numeric values and duplicate input configurations. Invalid data cause a clear error so they cannot silently change our results. All 768 original rows pass these checks. The original Question 3 script also checks its two target columns.

We use pandas for grouping, NumPy for calculations, SciPy for Welch's t-test and linear least-squares fitting, and Matplotlib for labeled figures. Each question prints its metrics and saves a readable text report, an image of the printed output, plots, and relevant CSV files.

### Question 1 Method

Group heating loads by height and calculate count, mean, and sample standard deviation. Then calculate heating-load means at each available height/surface-area combination and fit heating load against surface area separately within each height group. Report slope, R-squared, and RMSE.

As proposed in Phase I, also report an **exploratory two-sided Welch's t-test** comparing the height groups. H0: the two groups have equal population mean heating loads. Ha: they differ. Alpha = 0.05. The repeated simulated designs do not meet a simple independent-random-sample interpretation, so its p-value is not the basis for a causal height claim.

### Question 2 Method

Group by glazing fraction and orientation code. Calculate group count, mean cooling load, and sample standard deviation. Fit `cooling = slope * glazing + intercept` to all individual rows separately for each orientation. Report slope, intercept, Pearson r, R-squared, and RMSE. Plot group means, individual loads and fitted lines, and residuals.

The mean plot summarizes designs, while the regression evaluates how much individual variation glazing alone describes. Other design features and glazing distributions remain mixed within these groups. These descriptive comparisons do not test a statistically significant glazing-orientation interaction.

### Question 3 Method

Fit `cooling = slope * heating + intercept` to all 768 load pairs. Calculate Pearson r, R-squared, and RMSE, and plot the data, fitted line, and residuals. RMSE = square root of the mean squared residual. R-squared = 1 minus residual sum of squares divided by total sum of squares.

Questions 2 and 3 both use data fitting, satisfying the requirement that at least two questions use statistical analysis, fitting, or signal processing.

## Results and Conclusions

### Question 1: Height and Surface Area

| Height (dataset units) | Count | Mean heating load | Sample standard deviation |
|---|---:|---:|---:|
| 3.5 | 384 | 13.338505 | 2.671757 |
| 7.0 | 384 | 31.275885 | 5.954589 |

The higher-height configurations average **17.937380 more heating-load units**, or **134.48% higher** relative to the lower-height group.

| Height | Within-group surface-area slope | R-squared | RMSE |
|---|---:|---:|---:|
| 3.5 | 0.030480 | 0.228442 | 2.343770 |
| 7.0 | 0.057104 | 0.215239 | 5.268104 |

The exploratory Welch test gives t = 53.857127 and p = 2.336039e-217. At alpha = 0.05, the conventional independent-sample calculation rejects equal means. Related simulated designs and confounding limit that interpretation.

**Answer:** Taller configurations have higher mean heating loads in these simulations, and heating load generally increases with surface area within each height group. However, the surface-area ranges do not overlap: 686.0-808.5 in the lower group and 514.5-661.5 in the higher group. We therefore cannot isolate height's effect at the same surface area. The result supports an association, not an independent causal height effect.

![Question 1 plots](results/question1_plots.png)

![Question 1 printed metrics](results/question1_output.png)

[Text output](results/question1_output.txt) | [Height summary](results/question1_height_summary.csv) | [Surface-area summary](results/question1_surface_summary.csv) | [Within-height fits](results/question1_surface_fits.csv)

### Question 2: Glazing and Orientation

| Glazing fraction | Orientation 2 | Orientation 3 | Orientation 4 | Orientation 5 |
|---|---:|---:|---:|---:|
| 0.00 | 20.2800 | 18.9417 | 18.9208 | 20.6825 |
| 0.10 | 22.9977 | 22.7460 | 22.8125 | 23.1860 |
| 0.25 | 24.8642 | 24.6717 | 24.8385 | 25.1962 |
| 0.40 | 26.8167 | 26.5942 | 26.9018 | 27.3330 |

Values above are mean cooling loads in dataset units. Glazing 0.00 has 12 configurations per orientation; each other glazing group has 60. Means average across the available designs and glazing distributions.

| Orientation | Count | Slope | Intercept | R-squared | RMSE |
|---|---:|---:|---:|---:|---:|
| 2 | 192 | 13.912094 | 21.343884 | 0.037345 | 9.403671 |
| 3 | 192 | 14.911635 | 20.817638 | 0.045705 | 9.071361 |
| 4 | 192 | 15.715684 | 20.796949 | 0.050067 | 9.113677 |
| 5 | 192 | 14.732470 | 21.500723 | 0.040160 | 9.588792 |

For each row, `cooling = slope * glazing + intercept`. Slopes are load units per 1.0 glazing fraction.

**Answer:** Mean cooling load increases with glazing in all four orientations. Increasing glazing from 0.00 to 0.40 corresponds to an average increase of **6.54-7.98 load units**, depending on orientation. At any fixed glazing level, orientation means span about **0.44-1.76 units**. Glazing trends are more prominent than these orientation differences in the group means.

However, the glazing-only models explain only **3.73-5.01%** of individual cooling-load variation. The large remaining spread means that window area alone is a weak predictor across these mixed designs. We did not establish a statistically significant orientation interaction or a causal glazing effect.

![Question 2 plots](results/question2_plots.png)

![Question 2 diagnostics](results/question2_diagnostics.png)

![Question 2 printed metrics](results/question2_output.png)

[Text output](results/question2_output.txt) | [Group statistics](results/question2_group_summary.csv) | [Fitted models](results/question2_fits.csv) | [Predictions and residuals](results/question2_predictions.csv)

### Question 3: Heating and Cooling Loads

| Metric | Result |
|---|---:|
| Configurations | 768 |
| Pearson r | 0.975862 |
| Slope | 0.920068 |
| Intercept | 4.063630 |
| R-squared | 0.952306 |
| RMSE | 2.076251 |

**Cooling load = 0.920068 × heating load + 4.063630**

**Answer:** Heating and cooling loads have a strong positive linear relationship. The fitted line describes approximately **95.23%** of cooling-load variation in this dataset. This agrees with our expected positive relationship. The residual plot shows patterns and changing spread, so the line does not capture every configuration.

RMSE is the error on the same data used for fitting, not a test of new-building accuracy. Correlation does not establish that heating causes cooling or vice versa. Common building features may influence both.

![Question 3 plots](results/question3_plots.png)

![Question 3 printed metrics](results/question3_output.png)

[Text output](results/question3_output.txt) | [Predictions and residuals](results/question3_predictions.csv)

## Overall Conclusions

The three analyses show different kinds of relationships. The height groups have substantially different average heating loads, but geometry prevents a clean comparison at equal surface area. Glazing increases average cooling load across orientations, yet glazing alone describes little of the variation between configurations. Heating load provides a much stronger linear description of cooling load within this simulation dataset.

We expected positive trends, and the results generally support those expectations. The main lesson is that a visible group trend does not guarantee an accurate prediction for an individual building. Additional measured buildings and independent validation would be needed to assess real-world prediction. To separate geometry effects, we would need designs with overlapping surface areas and comparable other features.

## Presentation and Demonstration

The final slides are in [presentation/ENGR315_Final_Presentation.pdf](presentation/ENGR315_Final_Presentation.pdf). See [the speaking script](presentation/Presentation_Script.md) and [the timed demo guide](demo/Demo_Recording_Guide.md).

The team must record an actual 5-6 minute MP4 demonstration showing the repo, source code, execution of all three questions, and generated outputs. The provided guide is a recording aid, not a substitute for that recording.

## Individual Reflections

Each teammate must write their own reflection for Phase III-b. Prompts and a draft for Wyatt to personalize are in [reflections.md](reflections.md). We do not claim that any member has completed their personal reflection or delivered the presentation yet.

## Actions and Status

- [x] Complete analysis code for all three questions.
- [x] Save printed metrics, graphs, and supporting data.
- [x] Interpret results and discuss limitations for every question.
- [x] Add reproducible execution instructions.
- [x] Prepare presentation slides and speaking/demo scripts.
- [ ] Upload these final files to GitHub and verify the image links.
- [ ] Have teammates reproduce results and rehearse.
- [ ] Record the actual 5-6 minute MP4 code demonstration.
- [ ] Submit the presentation PDF and demonstration MP4 to Phase III-a.
- [ ] Present and run the code during the scheduled class session.
- [ ] Add the original proposal and each member's personal reflection for Phase III-b.
- [ ] Submit the final repository URL to Phase III-b.

## References and Source Files

1. Tsanas, A., & Xifara, A. (2012). *Energy Efficiency* [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C51307
2. Dataset and original spreadsheet: https://archive.ics.uci.edu/dataset/242/energy+efficiency
3. Dataset license: [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/). Original data retained without modification.
4. SciPy linear regression: https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.linregress.html
5. SciPy Welch's t-test: https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.ttest_ind.html
6. The Energizing Engineers. *How Building Design Affects Energy Efficiency*, ENGR 315 Phase 0 proposal.
7. JMU ENGR 315 project instructions and Phase III-a assignment/rubric.
