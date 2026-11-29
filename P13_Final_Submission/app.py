"""Interactive Streamlit interface for P13 / G18."""
import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
from cleaning import clean_data
from analysis import engineer_features, analyze
from regex_extraction import parse_listing
from visualization import charts
ROOT = Path(__file__).resolve().parent

st.set_page_config(page_title='Real Estate Price Analysis | P13', page_icon='🏠', layout='wide')
st.title('Real Estate Price Analysis Tool')
st.caption('PROJECT P13  •  GROUP G18  |  Python analytics dashboard')
st.sidebar.header('Dataset & filters')
upload = st.sidebar.file_uploader('Upload real estate CSV', type=['csv'])
st.sidebar.download_button('Download sample CSV', (ROOT/'listings.csv').read_bytes(), 'listings.csv', 'text/csv')
try:
    raw = pd.read_csv(upload if upload is not None else ROOT/'listings.csv')
    required = {'locality','parking','price_lakh','area_sqft','bedrooms','age_years'}
    if missing := required - set(raw.columns):
        raise ValueError('Missing columns: ' + ', '.join(sorted(missing)))
    df = engineer_features(clean_data(raw))
except Exception as exc:
    st.error(f'Unable to read dataset: {exc}')
    st.stop()
if upload is None:
    st.info('Using synthetic Pune-area sample data for academic demonstration.')
if df.empty:
    st.error('No valid properties remain after cleaning. Upload another CSV.')
    st.stop()
locations = sorted(df.locality.unique())
loc = st.sidebar.multiselect('Locality', locations, default=locations)
bhks = sorted(df.bedrooms.unique())
bhk = st.sidebar.multiselect('Bedrooms (BHK)', bhks, default=bhks)
parks = sorted(df.parking.unique())
parking = st.sidebar.multiselect('Parking', parks, default=parks)
lo, hi = float(df.price_lakh.min()), float(df.price_lakh.max())
price = st.sidebar.slider('Price range (₹ lakh)', lo, hi, (lo, hi)) if lo < hi else (lo, hi)
view = df[df.locality.isin(loc) & df.bedrooms.isin(bhk) & df.parking.isin(parking) & df.price_lakh.between(*price)]
page = st.sidebar.radio('Navigation', ['Dashboard','Dataset management','Data cleaning','Price analysis','Visualizations','Regex extraction','Reports'])

def download(label, table, filename, index=False):
    st.download_button(label, table.to_csv(index=index).encode('utf-8'), filename, 'text/csv')

def show_chart(fig):
    fig.tight_layout()
    st.pyplot(fig)
    plt.close(fig)

if page == 'Dataset management':
    st.header('Raw dataset')
    st.metric('Original rows', len(raw))
    st.dataframe(raw, use_container_width=True)
    st.caption('CSV columns: locality, parking, price_lakh, area_sqft, bedrooms, age_years. Prices must be in lakh.')
elif page == 'Data cleaning':
    st.header('Preprocessing & feature engineering')
    a,b,c = st.columns(3)
    a.metric('Original rows', len(raw)); b.metric('Valid rows', len(df)); c.metric('Rows removed', len(raw)-len(df))
    st.write('Standardizes locality and parking, converts numeric values, removes duplicates and invalid essential values, fills missing age with the median (or zero if no age is available).')
    st.subheader('Before cleaning'); st.dataframe(raw, use_container_width=True)
    st.subheader('After cleaning'); st.dataframe(df, use_container_width=True)
    st.code('price_per_sqft = price_lakh * 100000 / area_sqft')
    st.write('Budget: below 50 lakh • Mid-range: 50 to below 100 lakh • Premium: 100 lakh and above')
    download('Download cleaned dataset', df, 'cleaned_listings.csv')
elif page == 'Regex extraction':
    st.header('Extract details from free-text listings')
    text = st.text_area('Property description', '3 BHK, 1,450 sq ft in Baner, ₹1.2 Cr')
    if st.button('Extract property details', type='primary'):
        try:
            result = parse_listing(text)
            st.success('Listing extracted successfully')
            st.dataframe(pd.DataFrame([result]), hide_index=True)
            st.json(result)
        except ValueError:
            st.warning('Use a format such as: 2 BHK, 950 sqft in Wakad, ₹85 Lakh')
else:
    if view.empty:
        st.warning('No properties match your filters. Change the sidebar selections.')
        st.stop()
    stats, corr, amenities = analyze(view)
    if page == 'Dashboard':
        a,b,c,d = st.columns(4)
        a.metric('Properties', len(view)); b.metric('Average price', f'₹{view.price_lakh.mean():,.2f} L'); c.metric('Average area', f'{view.area_sqft.mean():,.0f} sqft'); d.metric('Avg. price / sqft', f'₹{view.price_per_sqft.mean():,.0f}')
        st.subheader('Average price by locality (₹ lakh)'); st.bar_chart(stats.avg_price_lakh)
        st.subheader('Price brackets'); st.bar_chart(view.price_bracket.value_counts())
        st.subheader('Matching properties'); st.dataframe(view, use_container_width=True)
    elif page == 'Price analysis':
        st.header('Comparative locality statistics')
        st.dataframe(stats.round(2), use_container_width=True)
        st.subheader('Parking comparison'); st.dataframe(amenities.round(2))
        st.subheader('Price brackets'); st.dataframe(view.price_bracket.value_counts().rename('Listings'))
        st.caption('Comparisons are descriptive, not evidence that parking causes higher prices.')
    elif page == 'Visualizations':
        st.header('Matplotlib visualizations')
        for name, fig in charts(view, stats, corr):
            show_chart(fig)
        st.caption('N/A indicates undefined correlation. Correlation is not causation.')
    elif page == 'Reports':
        st.header('Download filtered analysis reports')
        for title, table, filename, index in [('Matching properties',view,'filtered_listings.csv',False),('Locality statistics',stats,'locality_stats.csv',True),('Correlation',corr,'correlation.csv',True),('Parking analysis',amenities,'amenity_stats.csv',True)]:
            st.subheader(title); st.dataframe(table.round(2)); download('Download '+title,table,filename,index)
