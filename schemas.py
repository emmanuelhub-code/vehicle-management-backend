from pydantic import BaseModel

# VEHICLES
class VehicleBase(BaseModel):
    name: str
    type: str
    price_per_day: float

class VehicleCreate(VehicleBase):
    pass

class Vehicle(VehicleBase):
    id: int
    class Config:
        from_attributes = True  # Pydantic v2 replacement for orm_mode

# CUSTOMERS
class CustomerBase(BaseModel):
    name: str
    email: str

class CustomerCreate(CustomerBase):
    pass

class Customer(CustomerBase):
    id: int
    class Config:
        from_attributes = True

# RENTALS
class RentalBase(BaseModel):
    vehicle_id: int
    customer_id: int
    days: int

class RentalCreate(RentalBase):
    pass

class Rental(RentalBase):
    id: int
    class Config:
        from_attributes = True
