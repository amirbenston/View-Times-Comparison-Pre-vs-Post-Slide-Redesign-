# Viewing Time A/B Test Pre vs Post Slide Redesign 
Statistical analysis of student viewing times before and after a slide redesign using Python, including descriptive statistics, outlier detection, and side by side histograms for visual comparison.

## Description
Analysis of student viewing times from an A/B test comparing the original slide set (control) to the redesigned slide set (treatment). Each dataset (`control.txt` and `treatment.txt`) contains viewing times in minutes for individual students. The goal is to determine whether the slide redesign led to increased viewing time and whether decreasing the average number of words per slide was an effective change.

## Quick Demo
![Viewing Time Comparison](viewtimehistosidebyside.png) 
The treatment group's viewing times are more compact than the control group's, indicating fewer outliers and more consistent viewing behavior. Viewing times are also higher for the treatment group, with the typical viewing time being 17-18 minutes versus 12-13 minutes for the control group, suggesting the slide redesign was effective.

## Setup and Run
1. Clone this repository:
   ```bash
   git clone https://github.com/amirbenston/Viewing-Time-AB-Test-Slide-Redesign.git
   cd Viewing-Time-AB-Test-Slide-Redesign
   ```

2. Make sure the data files are in the `data/` folder:
   - `data/control.txt`
   - `data/treatment.txt`

3. (Optional) Create and activate a virtual environment.

4. Install dependencies:
   ```bash
   pip install matplotlib
   ```

5. Open and run the analysis notebook:
   ```bash
   jupyter notebook explore.ipynb
   ```
   or open `explore.ipynb` directly in VS Code and run all cells.

6. Review the output: 
- Descriptive statistics and outlier detection in the notebook.
- Generated side by side viewing time histograms.
- Interpretation of findings in the final cells and stakeholder focused prompts in `questions.md`

## Results 
Control Group (Pre Redesign):
- Mean Viewing Time: 12.45 minutes
- Standard Deviation: 3.26 minutes
- Outliers (2x stdev rule): 20 students

Treatment Group (Post Redesign):
- Mean Viewing Time: 16.8 minutes 
- Standard Deviation: 2.08 minutes
- Outliers (2x stdev rule): 0 students

The treatment group shows a higher and more consistent viewing times than the control group, suggesting the slide redesign was effective in keeping students more engaged.

