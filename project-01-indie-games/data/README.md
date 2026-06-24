# 📦 Dataset — `indie_games.csv`

The raw dataset file is **not included** in this repository.

## How to obtain it

This is a synthetic/illustrative dataset used for learning purposes.  
You can replicate a similar dataset or generate one with:

```python
import pandas as pd
import numpy as np

np.random.seed(42)
n = 500

df = pd.DataFrame({
    'GameID': range(1, n+1),
    'Title': [f'Game_{i}' for i in range(1, n+1)],
    'Genre': np.random.choice(['Action RPG', 'Platformer', 'Puzzle', 'Strategy',
                                'Simulation', 'Roguelite', 'Narrative',
                                'Metroidvania', 'Sci-Fi Shooter'], n),
    'Platform': np.random.choice(['PC', 'PC/Console', 'Console'], n),
    'SteamReviews': np.random.choice(['Overwhelmingly Positive', 'Very Positive',
                                       'Mostly Positive', 'Mixed', 'Mostly Negative'], n),
    'HasMultiplayer': np.random.choice(['Yes', 'No'], n),
    'ReleaseYear': np.random.randint(2018, 2025, n),
    'DevTeamSize': np.where(np.random.rand(n) < 0.1, np.nan,
                             np.random.randint(1, 20, n)),
    'DevelopmentMonths': np.random.randint(6, 60, n),
    'PricUSD': np.where(np.random.rand(n) < 0.08, np.nan,
                         np.round(np.random.uniform(2.99, 29.99, n), 2)),
    'MetacriticScore': np.where(np.random.rand(n) < 0.12, np.nan,
                                  np.random.randint(40, 95, n)),
    'AvgPlaytimeHours': np.round(np.random.uniform(1, 80, n), 1),
    'CopiesSold': np.random.randint(1000, 500000, n)
})

df.to_csv('indie_games.csv', index=False)
print("Dataset generated:", df.shape)
```

Place the generated (or obtained) `indie_games.csv` in this `data/` folder before running the notebook.

---

> ⚠️ Never commit large data files directly to Git.  
> For datasets >10MB, use [Git LFS](https://git-lfs.github.com/) or host on Google Drive / Kaggle and link here.
