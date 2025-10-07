from fastapi import APIRouter, Query
from controllers.flight_controller import FlightController
from services.flight_service import FlightService
from pydantic import BaseModel
from typing import Optional

router = APIRouter(prefix="/flights", tags=["flights"])

# Pydantic models
class FlightCreate(BaseModel):
    destinationId: str
    origin: str
    airline: str
    price: float
    duration: str
    stops: int
    departureTime: str
    arrivalTime: str
    isDirect: bool = False

class FlightUpdate(BaseModel):
    destinationId: Optional[str] = None
    origin: Optional[str] = None
    airline: Optional[str] = None
    price: Optional[float] = None
    duration: Optional[str] = None
    stops: Optional[int] = None
    departureTime: Optional[str] = None
    arrivalTime: Optional[str] = None
    isDirect: Optional[bool] = None

@router.get("/")
async def get_all_flights(db, origin: Optional[str] = None):
    """Récupère tous les vols"""
    service = FlightService(db)
    controller = FlightController(service)
    return await controller.get_all(origin)

@router.get("/cheapest")
async def get_cheapest_flights(
    db,
    origin: str = Query(..., description="Ville d'origine"),
    limit: int = Query(5, ge=1, le=20)
):
    """Récupère les vols les moins chers"""
    service = FlightService(db)
    controller = FlightController(service)
    return await controller.get_cheapest(origin, limit)

@router.get("/direct")
async def get_direct_flights(db, origin: str = Query(...)):
    """Récupère les vols directs"""
    service = FlightService(db)
    controller = FlightController(service)
    return await controller.get_direct(origin)

@router.get("/destination/{destination_id}")
async def get_flights_by_destination(db, destination_id: str):
    """Récupère les vols pour une destination"""
    service = FlightService(db)
    controller = FlightController(service)
    return await controller.get_by_destination(destination_id)

@router.post("/")
async def create_flight(db, flight: FlightCreate):
    """Crée un nouveau vol"""
    service = FlightService(db)
    controller = FlightController(service)
    return await controller.create(flight.dict())

@router.put("/{flight_id}")
async def update_flight(db, flight_id: str, flight: FlightUpdate):
    """Met à jour un vol"""
    service = FlightService(db)
    controller = FlightController(service)
    data = {k: v for k, v in flight.dict().items() if v is not None}
    return await controller.update(flight_id, data)

@router.delete("/{flight_id}")
async def delete_flight(db, flight_id: str):
    """Supprime un vol"""
    service = FlightService(db)
    controller = FlightController(service)
    return await controller.delete(flight_id)
