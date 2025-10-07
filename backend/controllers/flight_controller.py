from fastapi import HTTPException
from services.flight_service import FlightService
from typing import List, Optional
import logging

logger = logging.getLogger(__name__)

class FlightController:
    def __init__(self, service: FlightService):
        self.service = service

    async def get_all(self, origin: Optional[str] = None) -> List[dict]:
        """Récupère tous les vols"""
        try:
            flights = await self.service.get_all_flights(origin)
            return {
                "success": True,
                "data": flights,
                "count": len(flights)
            }
        except Exception as e:
            logger.error(f"Controller error: {e}")
            raise HTTPException(status_code=500, detail=str(e))

    async def get_cheapest(self, origin: str, limit: int = 5) -> List[dict]:
        """Récupère les vols les moins chers"""
        try:
            flights = await self.service.get_cheapest_flights(origin, limit)
            return {
                "success": True,
                "data": flights,
                "count": len(flights)
            }
        except Exception as e:
            logger.error(f"Controller error: {e}")
            raise HTTPException(status_code=500, detail=str(e))

    async def get_by_destination(self, destination_id: str) -> List[dict]:
        """Récupère les vols pour une destination"""
        try:
            flights = await self.service.get_flights_by_destination(destination_id)
            return {
                "success": True,
                "data": flights,
                "count": len(flights)
            }
        except Exception as e:
            logger.error(f"Controller error: {e}")
            raise HTTPException(status_code=500, detail=str(e))

    async def get_direct(self, origin: str) -> List[dict]:
        """Récupère les vols directs"""
        try:
            flights = await self.service.get_direct_flights(origin)
            return {
                "success": True,
                "data": flights,
                "count": len(flights)
            }
        except Exception as e:
            logger.error(f"Controller error: {e}")
            raise HTTPException(status_code=500, detail=str(e))

    async def create(self, data: dict) -> dict:
        """Crée un nouveau vol"""
        try:
            flight = await self.service.create_flight(data)
            return {
                "success": True,
                "data": flight,
                "message": "Flight created successfully"
            }
        except ValueError as e:
            raise HTTPException(status_code=400, detail=str(e))
        except Exception as e:
            logger.error(f"Controller error: {e}")
            raise HTTPException(status_code=500, detail=str(e))

    async def update(self, flight_id: str, data: dict) -> dict:
        """Met à jour un vol"""
        try:
            flight = await self.service.update_flight(flight_id, data)
            if not flight:
                raise HTTPException(status_code=404, detail="Flight not found")
            return {
                "success": True,
                "data": flight,
                "message": "Flight updated successfully"
            }
        except HTTPException:
            raise
        except Exception as e:
            logger.error(f"Controller error: {e}")
            raise HTTPException(status_code=500, detail=str(e))

    async def delete(self, flight_id: str) -> dict:
        """Supprime un vol"""
        try:
            await self.service.delete_flight(flight_id)
            return {
                "success": True,
                "message": "Flight deleted successfully"
            }
        except Exception as e:
            logger.error(f"Controller error: {e}")
            raise HTTPException(status_code=500, detail=str(e))
