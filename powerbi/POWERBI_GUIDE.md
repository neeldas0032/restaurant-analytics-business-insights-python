# Power BI Dashboard – Step-by-Step Build Guide

Time needed: about 75–90 minutes. You need **Power BI Desktop** (free, Windows; install it from the Microsoft Store).

Everything is already prepared in this folder:

| File | What it is |
|---|---|
| `data/restaurants.csv` | Clean fact table – 1 row per restaurant (9,551 rows) |
| `data/restaurant_cuisines.csv` | Bridge table – 1 row per restaurant × cuisine (19,714 rows) |
| `DAX_Measures.dax` | All measures, ready to copy-paste |
| `restaurant_theme.json` | Colour theme for the report |

> If you change the raw data, regenerate the CSVs with `python scripts/prepare_powerbi_data.py`.

---

## Step 1 – Load the data (5 min)

1. Open Power BI Desktop → **Blank report**.
2. **Home → Get data → Text/CSV** → choose `powerbi/data/restaurants.csv` → **Load**.
3. Repeat for `powerbi/data/restaurant_cuisines.csv`.
4. In the **Data** pane on the right you should now see two tables: `restaurants` and `restaurant_cuisines`.

## Step 2 – Fix data types (5 min)

Go to **Table view** (grid icon on the left), click each column and check **Column tools → Data type**:

| Column | Type | Extra setting |
|---|---|---|
| Restaurant ID (both tables) | Whole number | Summarization: **Don't summarize** |
| Rating, Cost for Two (USD), Cost for Two (Local) | Decimal number | – |
| Votes, Price Range, Cuisine Count, Rating Text Order | Whole number | Price Range: **Don't summarize** |
| Latitude | Decimal number | Data category: **Latitude** |
| Longitude | Decimal number | Data category: **Longitude** |
| City | Text | Data category: **City** |
| Country | Text | Data category: **Country/Region** |

**Sort order:** click `Rating Text` → **Column tools → Sort by column → Rating Text Order**. (Charts will then show Not rated → Poor → … → Excellent instead of alphabetical.)

## Step 3 – Create the relationship (3 min)

1. Go to **Model view** (third icon on the left).
2. Power BI may have created the link already. If not, drag `restaurants[Restaurant ID]` onto `restaurant_cuisines[Restaurant ID]`.
3. Double-click the line and set:
   - Cardinality: **One to many (1:*)** – `restaurants` is the "one" side
   - Cross filter direction: **Both** (so clicking a cuisine filters every other visual)
4. Click **OK**.

## Step 4 – Add the DAX measures (10 min)

1. In the **Data** pane, select the `restaurants` table.
2. **Home → New measure**.
3. Copy **one** measure from `DAX_Measures.dax` (from its name down to the blank line), paste it in the formula bar, press **Enter**.
4. Repeat for all measures.
5. Formatting (select the measure → **Measure tools**):
   - `% Rated`, `% Online Delivery`, `% Table Booking`, `% Chain Outlets`, `% Excellent (4.5+)` → **Percentage**, 1 decimal
   - `Avg Rating`, `Weighted Avg Rating` → **Decimal**, 2 decimals
   - `Median Cost for Two (USD)` → **Currency ($)**, 0 decimals

## Step 5 – Apply the theme (1 min)

**View → Themes (dropdown arrow) → Browse for themes** → choose `powerbi/restaurant_theme.json`.

## Step 6 – Page 1: "Overview" (25 min)

Rename the page (double-click the tab at the bottom) to **Overview**.

Suggested layout (16:9 canvas):

```
┌──────────────────────────────────────────────────────────────┐
│ Title: Restaurant Analytics Dashboard        [Country][City] │
├──────────┬──────────┬──────────┬──────────┬──────────────────┤
│ Total    │ Avg      │ Total    │ % Online │ % Table          │
│ Restaur. │ Rating   │ Votes    │ Delivery │ Booking          │
├──────────┴──────────┴──────────┼──────────┴──────────────────┤
│  Map – restaurant locations    │ Top 10 Cities (bar)         │
│                                ├─────────────────────────────┤
│                                │ Top 10 Cuisines (bar)       │
├────────────────────────────────┴─────────────────────────────┤
│ Restaurants by Price Category (donut) │ Avg Rating by Price  │
└──────────────────────────────────────────────────────────────┘
```

Build each visual (click empty canvas → pick the visual in the **Visualizations** pane → drag fields into the wells):

1. **Title** – Insert → Text box → "Restaurant Analytics Dashboard" (size 20, bold).
2. **5 KPI cards** – visual **Card**; Field = `Total Restaurants`, `Avg Rating`, `Total Votes`, `% Online Delivery`, `% Table Booking` (one card each).
3. **Slicers** – visual **Slicer**; Field = `Country`. Format → Slicer settings → Style: **Dropdown**. Repeat with `City`.
4. **Map** – visual **Map** (globe icon). Latitude = `Latitude`, Longitude = `Longitude`, Bubble size = `Total Restaurants`, Tooltips = `Restaurant Name`, `Avg Rating`.
   - If the map is grey/disabled: **File → Options and settings → Options → Security → tick "Use Map and Filled Map visuals"**, then restart Power BI. (Or use the **Azure Map** visual instead.)
5. **Top 10 Cities** – visual **Clustered bar chart**; Y-axis = `City`, X-axis = `Total Restaurants`.
   - Filters pane → `City` → Filter type **Top N** → Show items **Top 10** → By value: drag `Total Restaurants` → **Apply filter**.
6. **Top 10 Cuisines** – **Clustered bar chart**; Y-axis = `restaurant_cuisines[Cuisine]`, X-axis = `Restaurants per Cuisine`. Apply the same Top N = 10 filter on `Cuisine`.
7. **Price Category** – visual **Donut chart**; Legend = `Price Category`, Values = `Total Restaurants`.
8. **Avg Rating by Price** – **Clustered column chart**; X-axis = `Price Category`, Y-axis = `Avg Rating`. Turn on **Data labels**.

## Step 7 – Page 2: "Ratings & Services" (20 min)

Add a new page (**+** at the bottom), name it **Ratings & Services**. Copy the slicers from page 1 (Ctrl+C / Ctrl+V → choose **Sync** when asked so both pages filter together).

1. **Rating distribution** – **Clustered column chart**; X-axis = `Rating Text`, Y-axis = `Total Restaurants`.
2. **Online delivery vs rating** – **Clustered column chart**; X-axis = `Has Online Delivery`, Y-axis = `Avg Rating`.
3. **Table booking vs rating** – **Clustered column chart**; X-axis = `Has Table Booking`, Y-axis = `Avg Rating`.
4. **Votes vs Rating** – visual **Scatter chart**; Values = `Restaurant Name`, X-axis = `Votes` (Sum), Y-axis = `Rating` (Average). Add a Filters-pane filter `Is Rated` = Yes. Tip: Format → X-axis → Scale type **Log** looks much better.
5. **Services by price range** – **Clustered column chart**; X-axis = `Price Category`, Y-axis = `% Online Delivery` and `% Table Booking`.
6. **Top restaurants table** – visual **Table**; columns = `Restaurant Name`, `City`, `Cuisines`, `Rating`, `Votes`. Sort by Votes (descending). Filters pane → Restaurant Name → Top N 15 by `Total Votes`.
7. Two more **Cards**: `% Rated` and `Weighted Avg Rating`.

## Step 8 – Polish (5 min)

- Give every visual a clear title (Format → General → Title).
- Align visuals: select several → **Format → Align**.
- **View → Page view → Fit to page**.
- Optional: add a cuisine slicer (`restaurant_cuisines[Cuisine]`, Dropdown with search on).

## Step 9 – Save & screenshot (5 min)

1. **File → Save as** → `powerbi/Restaurant_Analytics_Dashboard.pbix` (inside this repo).
2. Take a screenshot of each page (Win + Shift + S) and save them as:
   - `images/dashboard_overview.png`
   - `images/dashboard_ratings_services.png`

   The README already links to these exact file names.

## Step 10 – Push to GitHub

```bash
git add .
git commit -m "Add Power BI dashboard and screenshots"
git push
```

---

### Troubleshooting

| Problem | Fix |
|---|---|
| Cuisine slicer doesn't filter other visuals | Relationship cross-filter must be **Both** (Step 3) |
| Averages look too low (~2.6) | You used the raw `Dataset .csv`. Use `powerbi/data/restaurants.csv` – unrated restaurants are blank there, not 0 |
| Rating Text sorted A–Z | Do the **Sort by column** step (Step 2) |
| Map visual unavailable | Enable it in Options → Security (Step 6.4) or use Azure Map |
| Measure shows an error | Check the table name is exactly `restaurants` (lowercase) |
