from predict_engine import pashumitra_predict

symptoms = "vomiting diarrhea lethargy"

disease, prevention, urgency = pashumitra_predict(symptoms)

print("Possible Disease:", disease)
print("Urgency:", urgency)
print("Advice:", prevention)