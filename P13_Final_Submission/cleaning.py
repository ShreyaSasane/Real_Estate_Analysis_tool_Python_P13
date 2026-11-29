import pandas as pd
import numpy as np

def clean_data(df):
    df = df.copy().drop_duplicates()
    df['locality'] = df['locality'].astype('string').str.strip().str.title().replace('', pd.NA)
    df['parking'] = df['parking'].astype('string').str.strip().str.lower().map({'yes': 'Yes', 'no': 'No'}).fillna('Unknown')
    for col in ['price_lakh','area_sqft','bedrooms','age_years']:
        df[col] = pd.to_numeric(df[col].astype(str).str.replace(',', '', regex=False), errors='coerce')
    df = df.dropna(subset=['locality','price_lakh','area_sqft','bedrooms'])
    df = df[(df.price_lakh > 0) & (df.area_sqft > 0) & (df.bedrooms > 0) & (df.bedrooms % 1 == 0)].copy()
    df.loc[df.age_years < 0, 'age_years'] = np.nan
    median = df.age_years.median()
    df['age_years'] = df.age_years.fillna(median if pd.notna(median) else 0)
    return df.drop_duplicates().reset_index(drop=True)
