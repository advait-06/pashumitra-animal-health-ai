import sys
import os
import pandas as pd
df = pd.read_csv("dataset/pashumitra_preprocessed_dataset.csv")
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import streamlit as st
from predict_engine import pashumitra_predict
from utils.symptom_mapper import map_answers_to_symptoms


st.title("🐄 Pashumitra - Animal Health Assistant")

st.write("Answer the questions below to check your animal's health.")

# Select animal
animal = st.selectbox(
    "Select Animal",
    ["Dog", "Cat", "Cow", "Goat", "Horse", "Rabbit"]
)

# Questions
eating = st.selectbox(
    "Is the animal eating properly?",
    ["Yes", "No"]
)

vomiting = st.selectbox(
    "Is there vomiting?",
    ["Yes", "No"]
)

stool = st.selectbox(
    "Is the stool normal?",
    ["Yes", "No"]
)

lethargy = st.selectbox(
    "Is the animal weak or lethargic?",
    ["Yes", "No"]
)

# Button
if st.button("Check Health"):

    symptoms = map_answers_to_symptoms(
        eating,
        vomiting,
        stool,
        lethargy
    )

    predictions = pashumitra_predict(animal, symptoms)
    st.subheader("Possible Diseases")

    for i, (disease, confidence) in enumerate(predictions, 1):
        st.write(f"{i}. {disease} — {confidence:.1f}%")

    top_disease = predictions[0][0]

    row = df[
        (df["Animal"].str.lower() == animal.lower()) &
        (df["Disease"] == top_disease)
        ].iloc[0]

    st.subheader("Recommended Action")
    st.write(row["Prevention"])
