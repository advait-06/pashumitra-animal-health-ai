import pandas as pd
import joblib
import os

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.ensemble import RandomForestClassifier

df = pd.read_csv("../dataset/pashumitra_preprocessed_dataset.csv")

animals = df["Animal"].unique()

os.makedirs("animal_models", exist_ok=True)

for animal in animals:

    animal_df = df[df["Animal"] == animal]

    X = animal_df["Symptoms"]
    y = animal_df["Disease"]

    vectorizer = TfidfVectorizer()
    X_vector = vectorizer.fit_transform(X)

    model = RandomForestClassifier(n_estimators=200)
    model.fit(X_vector, y)

    joblib.dump(model, f"animal_models/{animal}_model.pkl")
    joblib.dump(vectorizer, f"animal_models/{animal}_vectorizer.pkl")

    print(f"{animal} model trained")