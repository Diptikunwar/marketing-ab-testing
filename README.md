# Marketing A/B Test Analysis

## 📌 Objective
To determine whether showing real advertisements drives
significantly higher conversions compared to showing public
service announcements (PSA), using statistical hypothesis testing.

## 📊 Dataset
- Source: [Kaggle - Marketing A/B Testing](https://www.kaggle.com/datasets/faviovaz/marketing-ab-testing)
- 588,101 users split into two groups:
  - **Ad group**: shown real advertisements
  - **PSA group**: shown public service announcements (control)

## 🔍 Methodology
1. Exploratory Data Analysis (EDA)
2. Conversion rate calculation per group
3. Chi-square statistical significance test
4. Day-of-week trend analysis

## 📈 Results

| Group | Users | Converted | Conversion Rate |
|-------|-------|-----------|-----------------|
| Ad    | 564,577 | 14,423  | 2.55%           |
| PSA   | 23,524  | 420     | 1.79%           |

### Statistical Test
- **Test used**: Chi-square test
- **p-value**: < 0.000001
- **Result**: Statistically significant (p < 0.05)
- **Lift**: 42.46% higher conversion in ad group

## 💡 Key Insights
- Showing real ads produces a **42.46% lift** in conversions
  compared to PSAs
- The difference is **statistically significant** — not due to
  random chance
- **Monday and Tuesday** show the highest conversion rates,
  suggesting optimal days to run campaigns
- Recommended action: prioritize real ad spend over PSA content,
  with campaign emphasis on early weekdays

## 🛠️ Tech Stack
Python, Pandas, SciPy, Matplotlib, Seaborn

## 📁 Project Structure
ab_testing_project/
├── data/
│   └── marketing_AB.csv
├── analysis.py
├── conversion_analysis.png
└── README.md

## ▶️ How to Run
pip install pandas scipy matplotlib seaborn
python analysis.py