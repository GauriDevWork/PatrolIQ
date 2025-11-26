import pandas as pd
def add_severity_score(df, col='Primary Type'):
    # Simple mapping example - adjust mapping as needed
    mapping = {
        'HOMICIDE': 10,
        'BATTERY': 6,
        'ROBBERY': 8,
        'THEFT': 4,
        'NARCOTICS': 3
    }
    df['Crime_Severity_Score'] = df[col].map(mapping).fillna(1)
    return df
