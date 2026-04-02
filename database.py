import pandas as pd
import os

FILE = "user_data.csv"

def save_user(username, movie, rating, status):
    if not os.path.exists(FILE):
        pd.DataFrame(columns=["user","movie","rating","status"]).to_csv(FILE, index=False)

    df = pd.DataFrame([[username, movie, rating, status]],
                      columns=["user","movie","rating","status"])
    df.to_csv(FILE, mode="a", header=False, index=False)

def load_user(username):
    if not os.path.exists(FILE):
        return pd.DataFrame()

    try:
        df = pd.read_csv(FILE)
    except:
        return pd.DataFrame()

    return df[df["user"] == username]