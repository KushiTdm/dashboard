from prisma import Prisma
from typing import List, Optional
import logging

logger = logging.getLogger(__name__)

class DestinationService:
    def __init__(self, db: Prisma):
        self.db = db

    async def get_all_destinations(self) -> List[dict]:
        """Récupère toutes les destinations"""
        try:
            destinations = await self.db.destination.find_many(
                order={'popularity': 'desc'}
            )
            return [dest.dict() for dest in destinations]
        except Exception as e:
            logger.error(f"Error fetching destinations: {e}")
            raise

    async def get_destination_by_id(self, destination_id: str) -> Optional[dict]:
        """Récupère une destination par ID"""
        try:
            destination = await self.db.destination.find_unique(
                where={'id': destination_id},
                include={
                    'flights': True,
                    'costs': True
                }
            )
            return destination.dict() if destination else None
        except Exception as e:
            logger.error(f"Error fetching destination {destination_id}: {e}")
            raise

    async def get_top_destinations(self, limit: int = 5) -> List[dict]:
        """Récupère les destinations les plus populaires"""
        try:
            destinations = await self.db.destination.find_many(
                order={'popularity': 'desc'},
                take=limit
            )
            return [dest.dict() for dest in destinations]
        except Exception as e:
            logger.error(f"Error fetching top destinations: {e}")
            raise

    async def create_destination(self, data: dict) -> dict:
        """Crée une nouvelle destination"""
        try:
            destination = await self.db.destination.create(data=data)
            return destination.dict()
        except Exception as e:
            logger.error(f"Error creating destination: {e}")
            raise

    async def update_destination(self, destination_id: str, data: dict) -> Optional[dict]:
        """Met à jour une destination"""
        try:
            destination = await self.db.destination.update(
                where={'id': destination_id},
                data=data
            )
            return destination.dict()
        except Exception as e:
            logger.error(f"Error updating destination {destination_id}: {e}")
            raise

    async def delete_destination(self, destination_id: str) -> bool:
        """Supprime une destination"""
        try:
            await self.db.destination.delete(where={'id': destination_id})
            return True
        except Exception as e:
            logger.error(f"Error deleting destination {destination_id}: {e}")
            raise

    async def search_destinations(self, query: str) -> List[dict]:
        """Recherche des destinations par nom ou pays"""
        try:
            destinations = await self.db.destination.find_many(
                where={
                    'OR': [
                        {'name': {'contains': query, 'mode': 'insensitive'}},
                        {'country': {'contains': query, 'mode': 'insensitive'}}
                    ]
                }
            )
            return [dest.dict() for dest in destinations]
        except Exception as e:
            logger.error(f"Error searching destinations: {e}")
            raise
