import re

def parse_listing(text):
    pattern = r'(\d+)\s*BHK\s*[,;-]?\s*(\d[\d,]*(?:\.\d+)?)\s*(?:sq\.?\s*ft\.?|sqft)\s*(?:in|at)\s+(.+?)\s*[,;-]?\s*₹\s*(\d[\d,]*(?:\.\d+)?)\s*(Lakh|Lac|Cr|Crore)\b'
    m = re.search(pattern, text, re.I)
    if not m:
        raise ValueError('Unsupported listing format: ' + text)
    bhk, area, locality, price, unit = m.groups()
    return {'bedrooms': int(bhk), 'area_sqft': float(area.replace(',', '')), 'locality': locality.strip(' ,;-'), 'price_lakh': float(price.replace(',', '')) * (100 if unit.lower() in ('cr','crore') else 1)}
