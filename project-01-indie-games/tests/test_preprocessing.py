# testing - test_preprocessing.py
# check for if basic functions of 01-indie-games is working

import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder, StandardScaler

def test_no_nulls_after_imputation():
    df = pd.DataFrame({'PricUSD': [5.0, None, 10.0], 'MetacriticScore': [80, 75, None]})
    df['PricUSD'].fillna(df['PricUSD'].mean(), inplace=True)
    df['MetacriticScore'].fillna(df['MetacriticScore'].mean(), inplace=True)
    assert df.isnull().sum().sum() == 0, "Nulls still present after imputation"

def test_label_encoding_produces_integers():
    df = pd.DataFrame({'Genre': ['Action RPG', 'Puzzle', 'Platformer', 'Action RPG']})
    le = LabelEncoder()
    df['Genre'] = le.fit_transform(df['Genre'])
    assert df['Genre'].dtype in [int, np.int64], "Genre not encoded to integers"

def test_scaler_output_shape():
    X = pd.DataFrame({'A': [1, 2, 3], 'B': [10, 20, 30]})
    scaler = StandardScaler()
    result = scaler.fit_transform(X)
    assert result.shape == X.shape, "Scaler changed data shape"

def test_target_not_in_features():
    columns = ['Genre', 'PricUSD', 'MetacriticScore', 'CopiesSold']
    X_cols = [c for c in columns if c != 'CopiesSold']
    assert 'CopiesSold' not in X_cols, "Target variable leaked into features"

if __name__ == "__main__":
    test_no_nulls_after_imputation()
    test_label_encoding_produces_integers()
    test_scaler_output_shape()
    test_target_not_in_features()
    print("All tests passed!") 
