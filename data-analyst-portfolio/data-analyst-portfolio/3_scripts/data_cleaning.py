import pandas as pd

def load_data(path='1_data/sales_data.csv'):
    df = pd.read_csv(path, parse_dates=['order_date'])
    return df

def clean_data(df):
    # Example cleaning steps
    df = df.drop_duplicates()
    df['revenue'] = df['quantity'] * df['unit_price'] * (1 - df['discount'])
    # Fill missing region with 'Unknown'
    if 'region' in df.columns:
        df['region'] = df['region'].fillna('Unknown')
    return df

def save_clean(df, out_path='1_data/sales_data_clean.csv'):
    df.to_csv(out_path, index=False)

if __name__ == '__main__':
    df = load_data()
    df = clean_data(df)
    save_clean(df)
    print('Cleaned data saved to 1_data/sales_data_clean.csv')
