# Pipeline Notes — Indie Game Preprocessing

## Design Decisions

### 1. Imputation Strategy: Mean vs. Median
Both `PricUSD` and `MetacriticScore` were visually inspected via `sns.distplot()`.  
Distributions were approximately normal with no significant skew → **mean imputation** was appropriate.  
If heavy right-skew or extreme outliers were present, median imputation would have been the safer choice.

### 2. Encoding Choices
- **LabelEncoder** used for all categorical variables (Genre, Platform, SteamReviews, HasMultiplayer)
- For a future improvement: `SteamReviews` is **ordinal** (Overwhelmingly Positive > Very Positive > ...) — LabelEncoder assignment depends on alphabetical sort, which may not preserve order. A manual `OrdinalEncoder` with explicit ordering would be more correct.
- `Genre` and `Platform` are **nominal** — ideally use **One-Hot Encoding** to avoid implying false ordinality. This is a known trade-off left for the next iteration.

### 3. Scaling: StandardScaler vs. MinMaxScaler
Histogram analysis showed several numeric columns had outliers.  
`MinMaxScaler` compresses to [0,1] but is sensitive to outliers (extreme values crush the rest).  
`StandardScaler` (z-score normalization) is more robust → chosen here.

### 4. Train/Test Split
- 80/20 split with `random_state=2` for reproducibility
- Scaling applied to full `X` for the preprocessed feature view; in a production pipeline, scaler should be `fit` on X_train only and `transform` applied to both X_train and X_test to prevent data leakage.

---

## Known Gaps / TODOs
- [ ] Switch `SteamReviews` from LabelEncoder to OrdinalEncoder with explicit rank order
- [ ] Switch `Genre` and `Platform` to OneHotEncoder
- [ ] Fix scaler: fit on X_train only, then transform X_train and X_test separately
- [ ] Add baseline Linear Regression + RMSE evaluation
- [ ] Add `SimpleImputer` from sklearn for cleaner imputation code

---

## File: `indie_games_preprocessing.ipynb`
The notebook is self-contained and runnable on Google Colab.  
Upload `indie_games.csv` to `/content/` before running all cells.
