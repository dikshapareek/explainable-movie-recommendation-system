import pandas as pd
import os

FILE = "data/users.csv"

def load_users():
    if not os.path.exists(FILE):
        pd.DataFrame(columns=["username", "password"]).to_csv(FILE, index=False)
    return pd.read_csv(FILE)

def signup(username, password):
    df = load_users()

    if username in df["username"].values:
        return False

    new_user = pd.DataFrame([[username, password]], columns=["username", "password"])
    df = pd.concat([df, new_user], ignore_index=True)
    df.to_csv(FILE, index=False)

    return True

def login(username, password):
    df = load_users()
    user = df[(df["username"] == username) & (df["password"] == password)]
    return not user.empty