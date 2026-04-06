def transform_data(df):
    df = df[['id', 'name', 'email', 'company']].copy()
    df['company'] = df['company'].apply(lambda x: x['name'])
    return df