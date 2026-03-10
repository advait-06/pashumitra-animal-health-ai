def map_answers_to_symptoms(eating, vomiting, stool, lethargy):

    symptoms = []

    if eating == "No":
        symptoms.append("loss_of_appetite")

    if vomiting == "Yes":
        symptoms.append("vomiting")

    if stool == "No":
        symptoms.append("diarrhea")

    if lethargy == "Yes":
        symptoms.append("lethargy")

    return " ".join(symptoms)