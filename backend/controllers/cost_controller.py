from fastapi import HTTPException
from services.cost_service import CostService
from typing import List, Dict
import logging

logger = logging.getLogger(__name__)

class CostController:
    def __init__(self, service: CostService):
        self.service = service

    async def get_by_destination(self, destination_id: str) -> List[dict]:
        """Récupère les coûts pour une destination"""
        try:
            costs = await self.service.get_costs_by_destination(destination_id)
            return {
                "success": True,
                "data": costs,
                "count": len(costs)
            }
        except Exception as e:
            logger.error(f"Controller error: {e}")
            raise HTTPException(status_code=500, detail=str(e))

    async def get_by_category(self, destination_id: str, category: str) -> List[dict]:
        """Récupère les coûts par catégorie"""
        try:
            costs = await self.service.get_costs_by_category(destination_id, category)
            return {
                "success": True,
                "data": costs,
                "count": len(costs)
            }
        except Exception as e:
            logger.error(f"Controller error: {e}")
            raise HTTPException(status_code=500, detail=str(e))

    async def get_breakdown(self, destination_id: str) -> Dict[str, List[dict]]:
        """Récupère le détail des coûts par catégorie"""
        try:
            breakdown = await self.service.get_cost_breakdown(destination_id)
            return {
                "success": True,
                "data": breakdown
            }
        except Exception as e:
            logger.error(f"Controller error: {e}")
            raise HTTPException(status_code=500, detail=str(e))

    async def compare(self, destination_ids: List[str], category: str) -> List[dict]:
        """Compare les coûts entre destinations"""
        try:
            costs = await self.service.compare_costs(destination_ids, category)
            return {
                "success": True,
                "data": costs,
                "count": len(costs)
            }
        except Exception as e:
            logger.error(f"Controller error: {e}")
            raise HTTPException(status_code=500, detail=str(e))

    async def create(self, data: dict) -> dict:
        """Crée un nouveau coût"""
        try:
            cost = await self.service.create_cost(data)
            return {
                "success": True,
                "data": cost,
                "message": "Cost created successfully"
            }
        except ValueError as e:
            raise HTTPException(status_code=400, detail=str(e))
        except Exception as e:
            logger.error(f"Controller error: {e}")
            raise HTTPException(status_code=500, detail=str(e))

    async def update(self, cost_id: str, data: dict) -> dict:
        """Met à jour un coût"""
        try:
            cost = await self.service.update_cost(cost_id, data)
            if not cost:
                raise HTTPException(status_code=404, detail="Cost not found")
            return {
                "success": True,
                "data": cost,
                "message": "Cost updated successfully"
            }
        except HTTPException:
            raise
        except Exception as e:
            logger.error(f"Controller error: {e}")
            raise HTTPException(status_code=500, detail=str(e))

    async def delete(self, cost_id: str) -> dict:
        """Supprime un coût"""
        try:
            await self.service.delete_cost(cost_id)
            return {
                "success": True,
                "message": "Cost deleted successfully"
            }
        except Exception as e:
            logger.error(f"Controller error: {e}")
            raise HTTPException(status_code=500, detail=str(e))
