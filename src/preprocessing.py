import pandas as pd

def load_data(path):
    return pd.read_csv(path)

def clean_data(df):
    df = df[['title','director','cast','listed_in','description']]
    df = df.fillna('')
    
    # Combine text columns
    df['content'] = df['title'] + " " + df['director'] + " " + df['cast'] + " " + df['listed_in'] + " " + df['description']
    
    return df