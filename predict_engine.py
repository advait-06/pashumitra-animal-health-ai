import joblib
import numpy as np
import pandas as pd

df = pd.read_csv("dataset/pashumitra_preprocessed_dataset.csv")

def pashumitra_predict(animal, symptoms):

    model = joblib.load(f"model/animal_models/{animal}_model.pkl")
    vectorizer = joblib.load(f"model/animal_models/{animal}_vectorizer.pkl")

    symptoms_vector = vectorizer.transform([symptoms])

    probabilities = model.predict_proba(symptoms_vector)[0]

    classes = model.classes_

    top_indices = np.argsort(probabilities)[::-1][:3]

    predictions = []

    for i in top_indices:
        disease = classes[i]
        confidence = probabilities[i] * 100
        predictions.append((disease, confidence))

    return predictions