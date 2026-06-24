# Project 01 — Indie Game Sales: Data Preprocessing Pipeline

**Domain:** Gaming Market Analysis  
**Goal:** Predict `CopiesSold` — a proxy for commercial success of indie games — using a cleaned, ML-ready feature matrix  
**Dataset:** `indie_games.csv` (500 indie game releases, 12 columns)

---

## Problem

Raw game data scraped from the web is messy: missing scores, inconsistent platform labels, unscaled numeric ranges.  
Before any model can learn, the data must be wrangled into shape.  
This project builds that preprocessing pipeline from scratch.

---

## Target Variable

`CopiesSold` — total units sold on Steam; a direct signal of market acceptance and commercial viability.

---

##  Features Used (11 input features)

| Feature | Type | Preprocessing Applied |
|---------|------|-----------------------|
| `Genre` | Categorical | Label Encoding |
| `Platform` | Categorical | Label Encoding |
| `SteamReviews` | Categorical (ordinal) | Label Encoding |
| `HasMultiplayer` | Binary Categorical | Label Encoding |
| `ReleaseYear` | Numeric | StandardScaler |
| `DevTeamSize` | Numeric | Mean Imputation + StandardScaler |
| `DevelopmentMonths` | Numeric | StandardScaler |
| `PricUSD` | Numeric | Mean Imputation + StandardScaler |
| `MetacriticScore` | Numeric | Mean Imputation + StandardScaler |
| `AvgPlaytimeHours` | Numeric | StandardScaler |
| `GameID` | Identifier | Dropped |

---

## Preprocessing Pipeline

```
Raw CSV
  │
  ├── 1. Null Audit              → game_data.isnull().sum()
  │
  ├── 2. Missing Value Imputation
  │       PricUSD          → mean (distribution checked: no outliers)
  │       MetacriticScore  → mean (distribution checked: near-normal)
  │
  ├── 3. Categorical Encoding    → LabelEncoder on Genre, SteamReviews,
  │                                HasMultiplayer, Platform
  │
  ├── 4. Drop Identifiers        → Title, GameID removed from X
  │
  ├── 5. Train/Test Split        → 80/20, random_state=2
  │
  └── 6. Feature Scaling         → StandardScaler on all numeric features
```

---

## Notebook

Open in Google Colab:  
[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](YOUR_COLAB_LINK_HERE)

Or view the `.ipynb` directly: [`notebooks/indie_games_preprocessing.ipynb`](./notebooks/indie_games_preprocessing.ipynb)

---

## Data

The dataset is **not committed** to this repository (file size + licensing).  
See [`data/README.md`](./data/README.md) for sourcing instructions.

---

## Key Observations

- **PricUSD** and **MetacriticScore** had missing values; mean imputation was appropriate after visual distribution check (near-normal, minimal skew)
- **Genre** encoded into 9 classes (0=Simulation → 8=Platformer)
- Histogram analysis revealed outliers in several numeric columns → StandardScaler chosen over MinMaxScaler

---

## Next Project

**Project 02** will build on this cleaned dataset by training regression models (Linear Regression, Decision Tree, Random Forest) and comparing RMSE scores.

---

*By Mudit Bhalla · [GitHub](https://github.com/muditbhalla)*
