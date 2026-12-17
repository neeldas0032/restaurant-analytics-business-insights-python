# 🍽️ Restaurant Analytics & Business Insights (Python + Power BI)

End-to-end analysis of **9,551 restaurants across 15 countries**: data cleaning, exploratory analysis and text analysis in Python, finished with an interactive **Power BI dashboard** for business users.

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458?logo=pandas&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-Text%20Analysis-F7931E?logo=scikitlearn&logoColor=white)
![Power BI](https://img.shields.io/badge/Power%20BI-Dashboard-F2C811?logo=powerbi&logoColor=black)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebooks-F37626?logo=jupyter&logoColor=white)

---

## 📌 Problem Statement

Restaurant platforms hold rich data on location, cuisine, price, services and customer ratings. This project answers practical business questions:

- Which cities and cuisines dominate the market?
- How are restaurants spread across price ranges?
- Do online delivery and table booking relate to better ratings?
- Does price level or popularity (votes) go with higher ratings?
- Which restaurant chains are the most common?

---

## 📊 Power BI Dashboard

An interactive Power BI dashboard built on a cleaned data model (restaurant fact table + cuisine bridge table) with DAX measures.

It includes KPI cards (total restaurants, average rating, % online delivery, % table booking), restaurants by city, top cuisines, price-category mix and average rating by price range.

![Dashboard – Overview](images/dashboard_overview.png)

➡️ File: [`powerbi/Restaurant_Analytics_Dashboard.pbix`](powerbi/) · Build guide: [`powerbi/POWERBI_GUIDE.md`](powerbi/POWERBI_GUIDE.md) · Measures: [`powerbi/DAX_Measures.dax`](powerbi/DAX_Measures.dax)

---

## 💡 Key Insights

| # | Insight |
|---|---|
| 1 | **India makes up ~91% of the data**, and **New Delhi alone has 5,473 restaurants (57%)**, followed by Gurgaon and Noida – the dataset is heavily Delhi-NCR focused. |
| 2 | **North Indian (3,960), Chinese (2,735) and Fast Food (1,986)** are the most common cuisines; restaurants list ~2 cuisines on average across 145 unique cuisines. |
| 3 | **~79% of restaurants are Budget or Moderate** (price range 1–2); only 6% are Luxury. |
| 4 | **22% of restaurants are unrated** (rating = 0). Including them drops the average rating from **3.44 to 2.67**, so they are treated as missing in the dashboard. |
| 5 | **Online delivery looks like it boosts ratings (3.25 vs 2.47) – but that's misleading.** Among rated restaurants only, delivery restaurants actually score slightly *lower* (3.38 vs 3.47). The raw gap comes from unrated restaurants rarely offering delivery. |
| 6 | **Rating rises with price:** Budget 3.24 → Moderate 3.38 → Premium 3.78 → Luxury 3.89 (rated restaurants). |
| 7 | **Table booking is a premium feature:** ~46% of Premium/Luxury restaurants offer it vs <1% of Budget ones; booking restaurants rate higher (3.59 vs 3.41). |
| 8 | **Votes and rating are moderately correlated (r ≈ 0.31)** – popular places tend to be better rated. |
| 9 | **Café Coffee Day (83), Domino's (79) and Subway (63)** are the most frequent chains; chain outlets rate slightly lower on average (3.34) than independents (3.49). |
| 10 | Cost for two converted to USD shows **India is by far the cheapest market** (median ≈ $7 vs ≈ $25 in the US and ≈ $53 in the UK). |

---

## 🗂️ Project Structure

```
restaurant-analytics-business-insights-python/
├── Dataset .csv                    # Raw dataset (Zomato restaurant data)
├── Level_1.ipynb                   # Basic EDA: cuisines, cities, price range, delivery
├── Level_2.ipynb                   # Ratings, votes, cuisine combos, locations, chains
├── Level_3.ipynb                   # Text analysis, votes vs rating, services vs price
├── scripts/
│   └── prepare_powerbi_data.py     # Cleans raw data -> Power BI-ready tables
├── powerbi/
│   ├── data/
│   │   ├── restaurants.csv         # Fact table (1 row per restaurant)
│   │   └── restaurant_cuisines.csv # Bridge table (restaurant x cuisine)
│   ├── DAX_Measures.dax            # All DAX measures
│   ├── restaurant_theme.json       # Report colour theme
│   ├── POWERBI_GUIDE.md            # Step-by-step dashboard build guide
│   └── Restaurant_Analytics_Dashboard.pbix
├── images/                         # Dashboard screenshots
├── requirements.txt
└── README.md
```

---

## 🔍 Analysis Breakdown

### Level 1 – Exploratory Analysis
- Dataset shape, data types and missing values (only `Cuisines` has 9 nulls)
- Top 3 cuisines and their share of restaurants
- City with the most restaurants and highest average rating
- Price range distribution
- Share of restaurants with online delivery and its link to ratings

### Level 2 – Ratings, Cuisines & Locations
- Rating distribution and rating buckets
- Average votes per restaurant
- Most common and highest-rated cuisine combinations
- Geographic scatter of restaurant locations (latitude/longitude)
- Restaurant chains – frequency and average ratings

### Level 3 – Advanced Insights
- Text analysis of rating labels with `CountVectorizer`
- Most- and least-voted restaurants
- Correlation between votes and rating
- Online delivery and table booking availability across price ranges

### Data Preparation for Power BI
[`scripts/prepare_powerbi_data.py`](scripts/prepare_powerbi_data.py):
- Maps country codes to country names
- Fixes mislabelled currencies (e.g. Philippines tagged as "Botswana Pula")
- Converts cost for two to **USD** (approx. 2018 rates) for fair cross-country comparison
- Treats rating `0` as **Not rated** (blank) instead of a real score
- Splits multi-cuisine strings into a **bridge table** for accurate cuisine counts
- Adds helper columns: price category labels, chain flag, primary cuisine, cuisine count

---

## 🧾 Dataset

| Property | Value |
|---|---|
| Rows / Columns | 9,551 / 21 |
| Countries | 15 |
| Cities | 141 |
| Key fields | Name, City, Cuisines, Cost for two, Price range, Table booking, Online delivery, Aggregate rating, Rating text, Votes, Latitude/Longitude |

Source: Zomato restaurant dataset (public, widely used for analytics practice).

---

## ▶️ How to Run

```bash
git clone https://github.com/neeldas0032/restaurant-analytics-business-insights-python.git
cd restaurant-analytics-business-insights-python
pip install -r requirements.txt

# Notebooks
jupyter notebook          # open Level_1 → Level_2 → Level_3

# Regenerate Power BI tables
python scripts/prepare_powerbi_data.py
```

Open `powerbi/Restaurant_Analytics_Dashboard.pbix` in **Power BI Desktop** to explore the dashboard.

---

## 🛠️ Tech Stack

**Python** (Pandas, NumPy, Matplotlib, Seaborn, scikit-learn) · **Jupyter Notebook** · **Power BI Desktop** (Power Query, DAX, data modelling)

---

## 👤 Author

**Neel Das** · B.Tech CSE (AI & ML)
GitHub: [@neeldas0032](https://github.com/neeldas0032)

⭐ If you found this project useful, consider giving it a star!
