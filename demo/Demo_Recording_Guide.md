# Phase III-a: 5-6 Minute Code Demonstration

This guide helps your team record the required MP4. It is not itself a recording. Target 5 minutes 30 seconds and rehearse before recording. The recording should visibly show actual execution of every question's code and include understandable spoken explanations.

## Before recording

1. Upload the final project files to GitHub using the paths in the upload guide.
2. Open the updated repository in a browser.
3. Open the local project folder in VS Code.
4. In the VS Code terminal, install dependencies once: `python -m pip install -r requirements.txt`.
5. Run `python run_all.py` once as a rehearsal. Fix any error before recording.
6. Increase VS Code's text size so the code and terminal are readable. Keep your scripts and the results folder visible in Explorer.
7. Close unrelated tabs and notifications. Keep the speaking script nearby.
8. Test a short recording and play it back to check your microphone and screen readability.

## Record on Windows 11

Open Start and search for **Snipping Tool**. Choose the video/Record mode, then New. You can also try Windows + Shift + R. Select a screen region large enough to show the browser and VS Code as you switch between them. Turn the microphone on, choose Start, and record your demonstration. Stop and save as **ENGR315_Final_Demo.mp4**. Play the saved video to confirm that sound and the complete recording are present.

If your Snipping Tool does not provide recording and microphone controls, use another installed screen recorder that records both your screen and voice and exports MP4. Do not substitute a slideshow of still results for actual code execution.

Official guidance: https://www.microsoft.com/en-us/windows/learning-center/how-to-use-snipping-tool-on-windows-screenshots-shortcuts-and-screen-recordings/

## Timed demonstration and suggested narration

Speaker assignments are suggestions for balanced involvement, not statements about who wrote each part. Adjust the words so everyone understands and can explain their portion.

### 0:00-0:40 — Wyatt: introduce the repository

**Show:** GitHub main page, README, and file list.

**Say:** “This is our public GitHub repository for How Building Design Affects Energy Efficiency. The README explains our dataset, questions, methods, results, and limitations. We included the original Excel dataset in the data folder. There is a separate Python script for each question, a shared helper for the new analyses, and a requirements file. The results folder contains readable reports, plots, and CSV files so someone else can check our calculations.”

### 0:40-1:10 — Wyatt: introduce the code and start all three analyses

**Show:** VS Code, `analysis_common.py`, and `run_all.py`.

**Say:** “The shared loader checks the ten column names and verifies that the data are numeric and finite. It also checks for duplicate input configurations. The scripts use paths relative to their own folder, so they do not depend on my computer's file location. This runner uses the same Python interpreter to execute all three question scripts. We will now run the project.”

**Do:** Type `python run_all.py` in the terminal and press Enter. Let all three questions finish. The terminal must show the real command and successful output. Use `py run_all.py` if your installation uses `py`.

### 1:10-2:20 — Bryson: Question 1

**Show:** `question1_analysis.py`, its printed metrics, and `results/question1_plots.png`.

**Say:** “For question one, we group heating loads by height and calculate means and standard deviations. We also examine surface area within each height group. The lower-height group averages 13.34 heating-load units, compared with 31.28 in the higher-height group. Each has 384 configurations, and the difference is about 17.94 units. In the chart, surface area generally rises with average heating load within each group. However, the two groups have no overlapping surface-area values. We cannot compare the heights while holding surface area the same. The exploratory Welch test gives a very small p-value, but the related simulated designs and geometry differences limit that test. We report an association rather than a causal effect of height.”

**Do:** Point to each height group and its separate surface-area range. Do not say the t-test controls for surface area.

### 2:20-3:35 — Bryson: Question 2

**Show:** `question2_analysis.py`, the terminal table or `results/question2_output.txt`, and `results/question2_plots.png`.

**Say:** “For question two, the code groups configurations by glazing area and orientation. It calculates average cooling loads and fits a line for each orientation. Here, the mean cooling load increases from zero glazing to a fraction of 0.40 in every orientation. Depending on orientation, the increase ranges from about 6.54 to 7.98 load units. Differences between the orientation means at a fixed glazing level are smaller. But the model table shows R-squared values of only about 0.037 to 0.050. That means glazing alone explains only about four to five percent of the individual variation. The scattered points show why the models are weak even though the average trend is clear. Other design variables also matter, and we did not test a significant orientation interaction.”

**Do:** Show the left mean plot and right individual-load plot. Briefly open `question2_diagnostics.png` if time permits.

### 3:35-4:45 — Luke: Question 3

**Show:** `question3_analysis.py`, its terminal metrics or text report, and `results/question3_plots.png`.

**Say:** “Question three fits cooling load against heating load. SciPy gives the slope, intercept, and correlation, while the script calculates R-squared and RMSE. The fitted equation is cooling equals 0.920068 times heating plus 4.063630. Correlation is about 0.976, and R-squared is about 0.9523, so the line describes 95.23 percent of cooling-load variation in this dataset. RMSE is about 2.08 load units. The upward scatterplot matches that strong positive association. In the residual plot, we can still see structure rather than a completely random cloud. The line is a useful summary, but it does not explain everything. These are errors on the same data used for fitting, rather than a test on unseen buildings.”

### 4:45-5:30 — Luke: outputs, conclusions, and reproducibility

**Show:** The `results` folder, one predictions CSV, and the README's run instructions and conclusions.

**Say:** “The scripts save their printed output as text and images, along with the graphs and supporting CSV files. These values match our slides and README. Someone who downloads the complete repository can install the listed packages and run the same command. Our main conclusions are that height groups differ but geometry is confounded, glazing raises average cooling load but is a weak predictor alone, and heating and cooling loads have a strong linear relationship in these simulations. We would need comparable geometry and independent measured data to make stronger claims about real buildings.”

## Check the saved MP4

- Duration is between 5 and 6 minutes.
- Microphone narration is audible throughout.
- Repo and relevant scripts are introduced.
- The video shows `python run_all.py` actually running all three scripts.
- Metrics and plots for all three questions are readable and explained.
- Values match the PDF presentation.
- The file plays correctly before uploading to Canvas.

Submit the presentation PDF and this actual MP4 to Phase III-a. The assignment also expects your scheduled in-class presentation and live demonstration.
