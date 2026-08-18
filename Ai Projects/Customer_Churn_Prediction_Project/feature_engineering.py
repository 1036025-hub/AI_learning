def create_features(df):
    df['Customer_Tenure_Years']=df['Months_on_book']/12
    df['Avg_Transaction_Value']=df['Total_Trans_Amt']/df['Total_Trans_Ct']
    return df
