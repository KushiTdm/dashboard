from fastapi import HTTPException
from services.destination_service import DestinationService
from typing import List, Optional
import logging

logger = logging.getLogger(__name__)

class DestinationController:
    def __init__(self, service: DestinationService):
        self.service = service

    async def get_all(self) -> List[dict]:
        """Récupère toutes les destinations"""
        try:
            destinations = await self.service.get_all_destinations()
            return {
                "success": True,
                "data": destinations,
                "count": len(destinations)
            }
        except Exception as e:
            logger.error(f"Controller error: {e}")
            raise HTTPException(status_code=500, detail=str(e))

    async def get_by_id(self, destination_id: str) -> dict:
        """Récupère une destination par ID"""
        try:
            destination = await self.service.get_destination_by_id(destination_id)
            if not destination:
                raise HTTPException(status_code=404, detail="Destination not found")
            return {
                "success": True,
                "data": destination
            }
        except HTTPException:
            raise
        except Exception as e:
            logger.error(f"Controller error: {e}")
            raise HTTPException(status_code=500, detail=str(e))

    async def get_top(self, limit: int = 5) -> List[dict]:
        """Récupère les destinations les plus populaires"""
        try:
            destinations = await self.service.get_top_destinations(limit)
            return {
                "success": True,
                "data": destinations,
                "count": len(destinations)
            }
        except Exception as e:
            logger.error(f"Controller error: {e}")
            raise HTTPException(status_code=500, detail=str(e))

    async def create(self, data: dict) -> dict:
        """Crée une nouvelle destination"""
        try:
            destination = await self.service.create_destination(data)
            return {
                "success": True,
                "data": destination,
                "message": "Destination created successfully"
            }
        except Exception as e:
            logger.error(f"Controller error: {e}")
            raise HTTPException(status_code=500, detail=str(e))

    async def update(self, destination_id: str, data: dict) -> dict:
        """Met à jour une destination"""
        try:
            destination = await self.service.update_destination(destination_id, data)
            if not destination:
                raise HTTPException(status_code=404, detail="Destination not found")
            return {
                "success": True,
                "data": destination,
                "message": "Destination updated successfully"
            }
        except HTTPException:
            raise
        except Exception as e:
            logger.error(f"Controller error: {e}")
            raise HTTPException(status_code=500, detail=str(e))

    async def delete(self, destination_id: str) -> dict:
        """Supprime une destination"""
        try:
            await self.service.delete_destination(destination_id)
            return {
                "success": True,
                "message": "Destination deleted successfully"
            }
        except Exception as e:
            logger.error(f"Controller error: {e}")
            raise HTTPException(status_code=500, detail=str(e))

    async def search(self, query: str) -> List[dict]:
        """Recherche des destinations"""
        try:
            destinations = await self.service.search_destinations(query)
            return {
                "success": True,
                "data": destinations,
                "count": len(destinations)
            }
        except Exception as e:
            logger.error(f"Controller error: {e}")
            raise HTTPException(status_code=500, detail=str(e))
