# src/bike_pipeline/data_cleaner.py
import pandas as pd
import numpy as np
import argparse

def clean_bike_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Cleans the raw Bike Sharing Demand dataset for regression modeling.
    Handles data type casting, drops target leaks, and prevents multicollinearity.
    """
    # Create a deep copy to prevent SettingWithCopyWarning
    cleaned_df = df.copy()
    
    # 1. Standardize column names (lowercase and strip spaces)
    cleaned_df.columns = cleaned_df.columns.str.lower().str.strip()
    
    # 2. Parse Datetime strings and extract granular temporal features
    if 'datetime' in cleaned_df.columns:
        cleaned_df['datetime'] = pd.to_datetime(cleaned_df['datetime'])
        cleaned_df['hour'] = cleaned_df['datetime'].dt.hour
        cleaned_df['month'] = cleaned_df['datetime'].dt.month
        cleaned_df['day_of_week'] = cleaned_df['datetime'].dt.dayofweek
        cleaned_df['year'] = cleaned_df['datetime'].dt.year
        cleaned_df.drop(columns=['datetime'], errors='ignore', inplace=True)
    elif 'dteday' in cleaned_df.columns: # Alternative name in some UCI versions
        cleaned_df['dteday'] = pd.to_datetime(cleaned_df['dteday'])
        # If 'hr' column already exists in hourly dataset, just use day/month
        if 'hr' not in cleaned_df.columns:
            cleaned_df['hour'] = cleaned_df['dteday'].dt.hour
        cleaned_df['month'] = cleaned_df['dteday'].dt.month
        cleaned_df['day_of_week'] = cleaned_df['dteday'].dt.dayofweek
        cleaned_df['year'] = cleaned_df['dteday'].dt.year
        cleaned_df.drop(columns=['dteday'], errors='ignore', inplace=True)

    # 3. Drop Target Leaks (casual + registered = cnt)
    # Keeping these columns causes the model to trivialise the regression task
    leak_columns = ['casual', 'registered']
    cleaned_df.drop(columns=leak_columns, errors='ignore', inplace=True)
    
    # 4. Drop Multicollinear Features
    # 'atemp' (feeling temp) is heavily redundant with 'temp' 
    redundant_columns = ['atemp', 'instant']
    cleaned_df.drop(columns=redundant_columns, errors='ignore', inplace=True)
    
    # 5. Typecast Categorical fields encoded as Integers
    # This prevents regression models from treating them as continuous slopes
    cat_cols = ['season', 'holiday', 'workingday', 'weather', 'weathersit']
    for col in cat_cols:
        if col in cleaned_df.columns:
            cleaned_df[col] = cleaned_df[col].astype('category')
            
    # 6. Sanity Filter: Ensure no negative demands or values exist
    if 'cnt' in cleaned_df.columns:
        cleaned_df = cleaned_df[cleaned_df['cnt'] >= 0]
        
    return cleaned_df


def run_etl(input_file, output_file):
    df= pd.read_csv(input_file)

    df= clean_bike_data(df)
    df.to_csv(output_file)


if __name__=="__main__":
    parser = argparse.ArgumentParser(
        description="Clean Dataset."
    )

    # 2. Add Positional Arguments (Required parameters, no flags needed)
    parser.add_argument(
        "-i", 
        type=str, 
        help="Path to the raw dataset."
    )

    # 2. Add Positional Arguments (Required parameters, no flags needed)
    parser.add_argument(
        "-o", 
        type=str, 
        help="Path to the processed dataset."
    )

    args = parser.parse_args()

    # 6. Pass variables cleanly into the main execution function
    run_etl(
        input_file=args.i,
        output_file=args.o
    )