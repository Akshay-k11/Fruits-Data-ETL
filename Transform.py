import pandas as pd
from APIExtraction import get_data
# import json

url = "https://www.fruityvice.com/api/fruit/all"

data = get_data(url)

def to_df(data):
    df = pd.DataFrame(data)
    df_nutrition = df['nutritions'].apply(pd.Series)

    df_final = pd.concat([df.drop("nutritions", axis=1), df_nutrition], axis = 1)
    return df_final

print(to_df(data).columns)

