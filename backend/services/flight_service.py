from prisma import Prisma
from typing import List, Optional
import logging

logger = logging.getLogger(__name__)

class FlightService:
    def __init__(self, db: Prisma):
        self.db = db

    async def get_all_flights(self, origin: Optional[str] = None) -> List[dict]:
        """Récupère tous les vols, filtrés par origine si spécifié"""
        try:
            where = {'origin': origin} if origin else {}
            flights = await self.db.flight.find_many(
                where=where,
                order={'price': 'asc'},
                include={'destination': True}
            )
            return [flight.dict() for flight in flights]
        except Exception as e:
            logger.error(f"Error fetching flights: {e}")
            raise

    async def get_cheapest_flights(self, origin: str, limit: int = 5) -> List[dict]:
        """Récupère les vols les moins chers depuis une origine"""
        try:
            flights = await self.db.flight.find_many(
                where={'origin': origin},
                order={'price': 'asc'},
                take=limit,
                include={'destination': True}
            )
            return [flight.dict() for flight in flights]
        except Exception as e:
            logger.error(f"Error fetching cheapest flights: {e}")
            raise

    async def get_flights_by_destination(self, destination_id: str) -> List[dict]:
        """Récupère les vols pour une destination"""
        try:
            flights = await self.db.flight.find_many(
                where={'destinationId': destination_id},
                order={'price': 'asc'},
                include={'destination': True}
            )
            return [flight.dict() for flight in flights]
        except Exception as e:
            logger.error(f"Error fetching flights for destination: {e}")
            raise

    async def create_flight(self, data: dict) -> dict:
        """Crée un nouveau vol"""
        try:
            # Vérifier si la destination existe
            destination = await self.db.destination.find_unique(
                where={'id': data['destinationId']}
            )
            if not destination:
                raise ValueError(f"Destination {data['destinationId']} not found")
            
            flight = await self.db.flight.create(data=data)
            return flight.dict()
        except Exception as e:
            logger.error(f"Error creating flight: {e}")
            raise

    async def update_flight(self, flight_id: str, data: dict) -> Optional[dict]:
        """Met à jour un vol"""
        try:
            flight = await self.db.flight.update(
                where={'id': flight_id},
                data=data
            )
            return flight.dict()
        except Exception as e:
            logger.error(f"Error updating flight {flight_id}: {e}")
            raise

    async def delete_flight(self, flight_id: str) -> bool:
        """Supprime un vol"""
        try:
            await self.db.flight.delete(where={'id': flight_id})
            return True
        except Exception as e:
            logger.error(f"Error deleting flight {flight_id}: {e}")
            raise

    async def get_direct_flights(self, origin: str) -> List[dict]:
        """Récupère uniquement les vols directs"""
        try:
            flights = await self.db.flight.find_many(
                where={
                    'origin': origin,
                    'isDirect': True
                },
                order={'price': 'asc'},
                include={'destination': True}
            )
            return [flight.dict() for flight in flights]
        except Exception as e:
            logger.error(f"Error fetching direct flights: {e}")
            raise
