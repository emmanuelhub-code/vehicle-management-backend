from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI()

class Vehicle(BaseModel):
    id: int
    name: str
    type: str
    price: float
    rented: bool = False
    customer: str = ""

# In-memory storage for demo; replace with DB later
vehicles = [
    Vehicle(id=1, name="Toyota Corolla", type="Sedan", price=50),
    Vehicle(id=2, name="Honda Civic", type="Sedan", price=55),
    Vehicle(id=3, name="Ford Explorer", type="SUV", price=80),
    Vehicle(id=4, name="BMW X5", type="SUV", price=120),
]

@app.get("/vehicles", response_model=List[Vehicle])
def get_vehicles():
    return vehicles

@app.post("/rent/{vehicle_id}")
def rent_vehicle(vehicle_id: int, customer: str):
    for v in vehicles:
        if v.id == vehicle_id:
            if v.rented:
                return {"error": "Vehicle already rented"}
            v.rented = True
            v.customer = customer
            return v
    return {"error": "Vehicle not found"}
