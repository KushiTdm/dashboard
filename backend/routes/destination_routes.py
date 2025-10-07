from fastapi import APIRouter, Query
from controllers.destination_controller import DestinationController
from services.destination_service import DestinationService
from pydantic import BaseModel
from typing import Optional

router = APIRouter(prefix="/destinations", tags=["destinations"])

# Pydantic models pour la validation
class DestinationCreate(BaseModel):
    name: str
    country: str
    lat: float
    lng: float
    popularity: int
    averageCost: int
    monthlyRent: int
    foodCost: int
    transportCost: int
    imageUrl: Optional[str] = None
    description: Optional[str] = None

class DestinationUpdate(BaseModel):
    name: Optional[str] = None
    country: Optional[str] = None
    lat: Optional[float] = None
    lng: Optional[float] = None
    popularity: Optional[int] = None
    averageCost: Optional[int] = None
    monthlyRent: Optional[int] = None
    foodCost: Optional[int] = None
    transportCost: Optional[int] = None
    imageUrl: Optional[str] = None
    description: Optional[str] = None

@router.get("/")
async def get_all_destinations(db):
    """Récupère toutes les destinations"""
    service = DestinationService(db)
    controller = DestinationController(service)
    return await controller.get_all()

@router.get("/top")
async def get_top_destinations(db, limit: int = Query(5, ge=1, le=20)):
    """Récupère les destinations les plus populaires"""
    service = DestinationService(db)
    controller = DestinationController(service)
    return await controller.get_top(limit)

@router.get("/search")
async def search_destinations(db, q: str = Query(..., min_length=1)):
    """Recherche des destinations"""
    service = DestinationService(db)
    controller = DestinationController(service)
    return await controller.search(q)

@router.get("/{destination_id}")
async def get_destination(db, destination_id: str):
    """Récupère une destination par ID"""
    service = DestinationService(db)
    controller = DestinationController(service)
    return await controller.get_by_id(destination_id)

@router.post("/")
async def create_destination(db, destination: DestinationCreate):
    """Crée une nouvelle destination"""
    service = DestinationService(db)
    controller = DestinationController(service)
    return await controller.create(destination.dict())

@router.put("/{destination_id}")
async def update_destination(db, destination_id: str, destination: DestinationUpdate):
    """Met à jour une destination"""
    service = DestinationService(db)
    controller = DestinationController(service)
    data = {k: v for k, v in destination.dict().items() if v is not None}
    return await controller.update(destination_id, data)

@router.delete("/{destination_id}")
async def delete_destination(db, destination_id: str):
    """Supprime une destination"""
    service = DestinationService(db)
    controller = DestinationController(service)
    return await controller.delete(destination_id)
