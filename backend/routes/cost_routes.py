from fastapi import APIRouter, Query
from controllers.cost_controller import CostController
from services.cost_service import CostService
from pydantic import BaseModel
from typing import Optional, List

router = APIRouter(prefix="/costs", tags=["costs"])

# Pydantic models
class CostCreate(BaseModel):
    destinationId: str
    category: str
    itemName: str
    cost: float
    currency: str = "USD"

class CostUpdate(BaseModel):
    destinationId: Optional[str] = None
    category: Optional[str] = None
    itemName: Optional[str] = None
    cost: Optional[float] = None
    currency: Optional[str] = None

@router.get("/destination/{destination_id}")
async def get_costs_by_destination(db, destination_id: str):
    """Récupère les coûts pour une destination"""
    service = CostService(db)
    controller = CostController(service)
    return await controller.get_by_destination(destination_id)

@router.get("/destination/{destination_id}/breakdown")
async def get_cost_breakdown(db, destination_id: str):
    """Récupère le détail des coûts par catégorie"""
    service = CostService(db)
    controller = CostController(service)
    return await controller.get_breakdown(destination_id)

@router.get("/destination/{destination_id}/category/{category}")
async def get_costs_by_category(db, destination_id: str, category: str):
    """Récupère les coûts par catégorie"""
    service = CostService(db)
    controller = CostController(service)
    return await controller.get_by_category(destination_id, category)

@router.get("/compare")
async def compare_costs(
    db,
    destination_ids: List[str] = Query(...),
    category: str = Query(...)
):
    """Compare les coûts entre destinations"""
    service = CostService(db)
    controller = CostController(service)
    return await controller.compare(destination_ids, category)

@router.post("/")
async def create_cost(db, cost: CostCreate):
    """Crée un nouveau coût"""
    service = CostService(db)
    controller = CostController(service)
    return await controller.create(cost.dict())

@router.put("/{cost_id}")
async def update_cost(db, cost_id: str, cost: CostUpdate):
    """Met à jour un coût"""
    service = CostService(db)
    controller = CostController(service)
    data = {k: v for k, v in cost.dict().items() if v is not None}
    return await controller.update(cost_id, data)

@router.delete("/{cost_id}")
async def delete_cost(db, cost_id: str):
    """Supprime un coût"""
    service = CostService(db)
    controller = CostController(service)
    return await controller.delete(cost_id)
