from typing import Optional
from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel
class Patient(BaseModel):
	patient_id: Optional[int] = None
	name: str
	age: int

app = FastAPI()
patients=[]
@app.get("/", status_code=status.HTTP_200_OK)
async def read_root():
	try:
		return {"success": True, "message": "Root endpoint reached", "data": {"Hello": "World"}}
	except Exception as e:
		raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))

@app.get("/health", status_code=status.HTTP_200_OK)
async def health_check():
	try:
		return {"success": True, "message": "Service is healthy", "data": {"status": "healthy"}}
	except Exception as e:
		raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))

@app.get("/patients/", status_code=status.HTTP_200_OK)
async def get_patients(page: int = 1, limit: int = 10):
	try:
		return {"success": True, "message": "Patients fetched successfully", "data": {"page": page, "limit": limit, "patients": patients}}
	except Exception as e:
		raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))

@app.get("/patients/{patient_id}", status_code=status.HTTP_200_OK)
async def get_patient(patient_id: int):
	try:
		for p in patients:
			if p.patient_id == patient_id:
				return {"success": True, "message": "Patient fetched successfully", "data": {"patient": p}}
		raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Patient not found")
	except HTTPException:
		raise
	except Exception as e:
		raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))

@app.post("/patients/", status_code=status.HTTP_201_CREATED)
async def create_patient(patient: Patient):
	try:
		patient.patient_id = len(patients) + 1
		patients.append(patient)
		return {"success": True, "message": "Patient created successfully", "data": {"patient": patient}}
	except HTTPException:
		raise
	except Exception as e:
		raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))

@app.put("/patients/{patient_id}", status_code=status.HTTP_200_OK)
async def update_patient(patient_id: int, patient: Patient):
	try:
		for i, p in enumerate(patients):
			if p.patient_id == patient_id:
				patient.patient_id = patient_id
				patients[i] = patient
				return {"success": True, "message": "Patient updated successfully", "data": {"patient_id": patient_id, "updated_patient": patient}}
		raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Patient not found")
	except HTTPException:
		raise
	except Exception as e:
		raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))

@app.delete("/patients/{patient_id}", status_code=status.HTTP_200_OK)
async def delete_patient(patient_id: int):
	try:
		for i, p in enumerate(patients):
			if p.patient_id == patient_id:
				patients.pop(i)
				return {"success": True, "message": "Patient deleted successfully", "data": {"patient_id": patient_id}}
		raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Patient not found")
	except HTTPException:
		raise
	except Exception as e:
		raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))