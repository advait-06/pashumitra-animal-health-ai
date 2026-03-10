from symptom_mapper import map_answers_to_symptoms

symptoms = map_answers_to_symptoms(
    eating="No",
    vomiting="Yes",
    stool="No",
    lethargy="Yes"
)

print(symptoms)