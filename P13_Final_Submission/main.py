from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use("Agg")
from cleaning import clean_data
from analysis import engineer_features, analyze
from visualization import visualize
from regex_extraction import parse_listing
ROOT = Path(__file__).resolve().parent

def main():
    out=ROOT/'outputs'; out.mkdir(exist_ok=True)
    raw=pd.read_csv(ROOT/'listings.csv'); df=engineer_features(clean_data(raw))
    if len(df)<2: raise ValueError('At least two valid listings are required.')
    stats,corr,amenities=analyze(df)
    for name,table in [('cleaned_listings',df),('locality_stats',stats),('correlation',corr),('amenity_stats',amenities)]: table.to_csv(out/f'{name}.csv',index=name!='cleaned_listings')
    visualize(df,stats,corr,out)
    print(f'Raw rows: {len(raw)} | Clean rows: {len(df)}'); print('\nLocality statistics:\n',stats.round(2).to_string()); print('\nCorrelation:\n',corr.round(2)); print('\nParking comparison:\n',amenities.round(2)); print('\nPrice brackets:\n',df.price_bracket.value_counts())
    for text in ['2 BHK, 950 sqft in Wakad, ₹85 Lakh','3 BHK, 1,450 sq ft in Baner, ₹1.2 Cr']:
        print('\nRegex:',parse_listing(text))
    print('\nResults saved to',out)

if __name__ == "__main__": main()
