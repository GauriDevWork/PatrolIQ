import pandas as pd
import numpy as np
from datetime import datetime

def load_data(path):
    """Load CSV into DataFrame. Expects 'Date' column with datetime info and 'Latitude','Longitude'."""
    df = pd.read_csv(path, low_memory=False)
    return df

def basic_clean(df):
    # Drop completely empty rows
    df = df.dropna(how='all')
    # Ensure Date is datetime
    if 'Date' in df.columns:
        df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
    # Drop rows with no coordinates
    if {'Latitude','Longitude'}.issubset(df.columns):
        df = df.dropna(subset=['Latitude','Longitude'])
    return df

def extract_temporal_features(df):
    if 'Date' in df.columns:
        df['Hour'] = df['Date'].dt.hour
        df['DayOfWeek'] = df['Date'].dt.day_name()
        df['Month'] = df['Date'].dt.month
        df['IsWeekend'] = df['DayOfWeek'].isin(['Saturday','Sunday'])
    return df

def preprocess_pipeline(path, save_path=None):
    df = load_data(path)
    df = basic_clean(df)
    df = extract_temporal_features(df)
    if save_path:
        df.to_csv(save_path, index=False)
    return df
