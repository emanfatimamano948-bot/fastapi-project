from fastapi import FastAPI
import json

app = FastAPI()

# ✅ Correct file name (must exist in same folder)
with open("patients.json", "r") as file:
    data = json.load(file)

patients = data["patients"]
@app.get("/")
def read_root():
    return {"message": "Patient API with JSON data"}


# All patients
@app.get("/patients")
def get_patients():
    return {"patients": patients}


# View formatted list
@app.get("/patients/view")
def view_patients():
    return [
        {
            "Patient ID": p["id"],
            "Name": p["name"],
            "Age": p["age"],
            "Disease": p["disease"]
        }
        for p in patients
    ]


# Single patient
@app.get("/patients/{patient_id}")
def get_patient(patient_id: int):
    for patient in patients:
        if patient["id"] == patient_id:
            return patient
    return {"error": "Patient not found"}


# View single patient (clean format)
@app.get("/patients/view/{patient_id}")
def view_single_patient(patient_id: int):
    for p in patients:
        if p["id"] == patient_id:
            return {
                "Patient ID": p["id"],
                "Name": p["name"],
                "Age": p["age"],
                "Gender": p["gender"],
                "Disease": p["disease"]
            }
    return {"error": "Patient not found"}