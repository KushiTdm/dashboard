from prisma import Prisma
from typing import List, Optional, Dict
import logging

logger = logging.getLogger(__name__)

class CostService:
    def __init__(self, db: Prisma):
        self.db = db

    async def get_costs_by_destination(self, destination_id: str) -> List[dict]:
        """Récupère les coûts pour une destination"""
        try:
            costs = await self.db.costofliving.find_many(
                where={'destinationId': destination_id},
                order={'category': 'asc'}
            )
            return [cost.dict() for cost in costs]
        except Exception as e:
            logger.error(f"Error fetching costs: {e}")
            raise

    async def get_costs_by_category(self, destination_id: str, category: str) -> List[dict]:
        """Récupère les coûts par catégorie"""
        try:
            costs = await self.db.costofliving.find_many(
                where={
                    'destinationId': destination_id,
                    'category': category
                },
                order={'cost': 'asc'}
            )
            return [cost.dict() for cost in costs]
        except Exception as e:
            logger.error(f"Error fetching costs by category: {e}")
            raise

    async def get_cost_breakdown(self, destination_id: str) -> Dict[str, List[dict]]:
        """Récupère les coûts groupés par catégorie"""
        try:
            costs = await self.db.costofliving.find_many(
                where={'destinationId': destination_id}
            )
            
            # Grouper par catégorie
            breakdown = {}
            for cost in costs:
                category = cost.category
                if category not in breakdown:
                    breakdown[category] = []
                breakdown[category].append(cost.dict())
            
            return breakdown
        except Exception as e:
            logger.error(f"Error fetching cost breakdown: {e}")
            raise

    async def create_cost(self, data: dict) -> dict:
        """Crée un nouveau coût"""
        try:
            # Vérifier si la destination existe
            destination = await self.db.destination.find_unique(
                where={'id': data['destinationId']}
            )
            if not destination:
                raise ValueError(f"Destination {data['destinationId']} not found")
            
            cost = await self.db.costofliving.create(data=data)
            return cost.dict()
        except Exception as e:
            logger.error(f"Error creating cost: {e}")
            raise

    async def update_cost(self, cost_id: str, data: dict) -> Optional[dict]:
        """Met à jour un coût"""
        try:
            cost = await self.db.costofliving.update(
                where={'id': cost_id},
                data=data
            )
            return cost.dict()
        except Exception as e:
            logger.error(f"Error updating cost {cost_id}: {e}")
            raise

    async def delete_cost(self, cost_id: str) -> bool:
        """Supprime un coût"""
        try:
            await self.db.costofliving.delete(where={'id': cost_id})
            return True
        except Exception as e:
            logger.error(f"Error deleting cost {cost_id}: {e}")
            raise

    async def compare_costs(self, destination_ids: List[str], category: str) -> List[dict]:
        """Compare les coûts entre plusieurs destinations pour une catégorie"""
        try:
            costs = await self.db.costofliving.find_many(
                where={
                    'destinationId': {'in': destination_ids},
                    'category': category
                },
                include={'destination': True}
            )
            return [cost.dict() for cost in costs]
        except Exception as e:
            logger.error(f"Error comparing costs: {e}")
            raise
