# import pandas as pd

# def load_data():
#     df = pd.read_csv("data/Training.csv")
#     X = df.drop(columns=['prognosis'])
#     y = df['prognosis']
#     return X, y







import pandas as pd

def load_data():
    df = pd.read_csv("data/Training.csv")
    return df.drop("prognosis", axis=1), df["prognosis"]
