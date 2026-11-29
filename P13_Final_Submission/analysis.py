import pandas as pd
import numpy as np

def price_bracket(price):
    if price < 50: return 'Budget'
    elif price < 100: return 'Mid-range'
    else: return 'Premium'

def engineer_features(df):
    df = df.copy()
    df['price_per_sqft'] = df.price_lakh * 100000 / df.area_sqft
    df['price_bracket'] = df.price_lakh.apply(price_bracket)
    return df

def analyze(df):
    stats = df.groupby('locality').agg(listings=('price_lakh','size'), avg_price_lakh=('price_lakh', lambda x: np.mean(x.to_numpy())), median_price_lakh=('price_lakh', lambda x: np.median(x.to_numpy())), avg_price_per_sqft=('price_per_sqft', lambda x: np.mean(x.to_numpy())), std_price_lakh=('price_lakh', lambda x: np.std(x.to_numpy())))
    cols = ['price_lakh','area_sqft','bedrooms','age_years']
    with np.errstate(divide='ignore', invalid='ignore'):
        corr = pd.DataFrame(np.corrcoef(df[cols].to_numpy().T), index=cols, columns=cols)
    amenities = df.groupby('parking').price_lakh.agg(['count','mean'])
    return stats, corr, amenities
