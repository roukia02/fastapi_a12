from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()
appointments = []

class PatientInfo(BaseModel):
    name: str
    age: int
    phone: str

class Doctor(BaseModel):
    doctor_name: str
    specialty: str
    room: str

class Appointment(BaseModel):
    patient: PatientInfo
    doctor: Doctor
    date: str
    reason: str

@app.post("/appointment")
def book_appointment(appointment: Appointment):
    appointments.append(appointment)
    return {"message": "Appointment booked!", "appointment": appointment}

@app.get("/appointments")
def get_appointments():
    return appointments