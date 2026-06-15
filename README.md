# 🌍 Public Health Data Science: Hypertension Prevalence & Risk Factors Analysis in Serbia

[![Python Version](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://www.python.org/)
[![Dataset Size](https://img.shields.io/badge/Dataset-6,000%20Patients-green.svg)]()
[![Domain](https://img.shields.io/badge/Domain-HealthTech%20%2F%20Biostatistics-red.svg)]()

## 📌 Project Overview
This repository contains an advanced epidemiological and biostatistical study analyzing the **prevalence and risk factors of hypertension** using a clinical dataset of **6,000 adult patients** across major Serbian cities.

By implementing exploratory data analysis (EDA), parametric/non-parametric hypothesis testing, and binary logistic regression modeling, this project transforms raw healthcare data into an automated clinical insights pipeline suitable for public health institutions and HealthTech environments.

---

## 🔬 Core Objectives & Scientific Methods
1. **Prevalence Mapping:** Quantifying the burden of hypertension stratified by gender and age brackets.
2. **Hypothesis Testing:** Verifying risk associations using **Chi-Square Contingency tests** (Smoking vs. Hypertension) and **Independent T-Tests** (BMI comparison).
3. **Predictive Modeling:** Fitting a **Binary Logistic Regression (MLE)** model to determine **Odds Ratios (OR)** and identify primary continuous physiological drivers of hypertension.

---

## 🛠️ Tech Stack & Libraries
* **Language:** Python
* **Data Manipulation:** `pandas`, `numpy`
* **Statistical Modeling:** `statsmodels.formula.api` (Logit Regression)
* **Inference & Testing:** `scipy.stats` (chi2_contingency, ttest_ind)
* **Data Visualization:** `seaborn`, `matplotlib`

---

## 📈 Key Statistical Insights & Findings

### 1. Descriptive Epidemiology (Prevalence)
* **High Overall Burden:** Hypertension prevalence in this sample is exceptionally high at **87.65%** (5,259 out of 6,000 patients).
* **Gender Distribution:** There is no significant variance between genders. The prevalence is **87.55%** in females and **87.75%** in males.
* **Age Aggravation:** Hypertension shows a steep upward trend as the population ages:
  * **18-35 years:** 64.31%
  * **36-50 years:** 87.01%
  * **51-65 years:** 96.92%
  * **Preko 65 years:** **99.85%** (Critical saturation point).

### 2. Inferential Biostatistics & Hypothesis Testing
* **Smoking Lifestyle Factor (Chi-Square Test):**
  * *Result:* `p-value = 0.27576`
  * *Conclusion:* Since $p > 0.05$, there is no statistically significant baseline independence link between smoking alone and hypertensive diagnosis in this specific population.
* **Body Mass Index (Independent T-Test):**
  * *Result:* `p-value = 0.00000` (Highly significant).
  * *Conclusion:* Hypertensive patients have a **statistically higher mean BMI (26.10)** compared to the healthy control group (24.82).

### 3. Predictive Insights & Advanced Metrics (Binary Logistic Regression)
The Logit model successfully converged (`Pseudo R-squared = 0.3062`, `LLR p-value = 6.507e-295`), proving high global model significance. To provide true clinical interpretability, raw coefficients were exponentiated into **Odds Ratios (OR)** with **95% Confidence Intervals (CI)**:

| Variable | Odds Ratio (OR) | Lower CI (2.5%) | Upper CI (97.5%) | p-value | Significance |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Age** | 1.1040 | 1.0958 | 1.1123 | 0.0000 | ⭐ Significant (p < 0.05) |
| **BMI** | 1.1365 | 1.1098 | 1.1639 | 0.0000 | ⭐ Significant (p < 0.05) |
| **Smoking [T.Yes]** | 1.0733 | 0.8805 | 1.3082 | 0.4839 | Not Significant |
| **PhysicalActivity [Low]** | 1.0497 | 0.8230 | 1.3387 | 0.6961 | Not Significant |
| **PhysicalActivity [Moderate]**| 0.9603 | 0.7547 | 1.2220 | 0.7420 | Not Significant |

* **Age Impact:** For every additional year of age, the odds of developing hypertension increase by **10.40%** ($OR = 1.1040$).
* **BMI Impact:** Every unit increase on the BMI scale elevates the odds of hypertension by **13.65%** ($OR = 1.1365$). BMI and Age are the absolute dominant clinical drivers of blood pressure risks in this dataset.
* **Physical Activity:** Moderate physical activity shows a protective effect trend ($OR = 0.9603 < 1.0$), reducing risk odds, though it stays below the independent significance threshold in this multivariate setup.

---

## 📊 Visualizations Generated
The script automatically exports high-resolution plots:
1. `graf1.png` – Quantified distribution tracking hypertensive status across targeted age brackets.
2. `graf2.png` – Regression plot illustrating the positive correlation between Body Mass Index and Systolic Blood Pressure.
3. `graf3.png` – Box-and-whisker plot mapping blood pressure distributions across categorical physical activity levels.

---

## 📁 Repository Structure
```text
├── analiza_hipertenzije.py    # Main Python analytics & modeling script
├── blood_pressure_dataset.csv # Clinical dataset of 6,000 adult records
├── graf1.png                  # Age group distribution chart
├── graf2.png                  # BMI vs Systolic BP regression plot
├── graf3.png                  # Box-plot for physical activity levels
├── tabela.html                # Automated regional HTML matrix report
└── README.md                  # Documentation & statistical report