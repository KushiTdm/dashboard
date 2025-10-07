"""
Script de seed pour peupler la base de données avec des données initiales
"""
import asyncio
from prisma import Prisma
from dotenv import load_dotenv
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Données de seed
DESTINATIONS_DATA = [
    {
        "name": "Bali",
        "country": "Indonesia",
        "lat": -8.3405,
        "lng": 115.092,
        "popularity": 95,
        "averageCost": 1200,
        "monthlyRent": 450,
        "foodCost": 180,
        "transportCost": 80,
        "imageUrl": "https://images.unsplash.com/photo-1537996194471-e657df975ab4?w=800&q=80",
        "description": "Paradise island with stunning beaches and rich culture"
    },
    {
        "name": "Lisbon",
        "country": "Portugal",
        "lat": 38.7223,
        "lng": -9.1393,
        "popularity": 88,
        "averageCost": 1800,
        "monthlyRent": 850,
        "foodCost": 320,
        "transportCost": 90,
        "imageUrl": "https://images.unsplash.com/photo-1555881400-74d7acaacd8b?w=800&q=80",
        "description": "Historic city with colorful architecture and vibrant culture"
    },
    {
        "name": "Chiang Mai",
        "country": "Thailand",
        "lat": 18.7883,
        "lng": 98.9853,
        "popularity": 82,
        "averageCost": 900,
        "monthlyRent": 350,
        "foodCost": 150,
        "transportCost": 60,
        "imageUrl": "https://images.unsplash.com/photo-1598971639876-e3c5c85d1d3e?w=800&q=80",
        "description": "Mountain city known for temples and digital nomad community"
    },
    {
        "name": "Medellín",
        "country": "Colombia",
        "lat": 6.2442,
        "lng": -75.5812,
        "popularity": 75,
        "averageCost": 1100,
        "monthlyRent": 420,
        "foodCost": 200,
        "transportCost": 70,
        "imageUrl": "https://images.unsplash.com/photo-1568632234157-ce7aecd03d0d?w=800&q=80",
        "description": "City of eternal spring with innovative urban development"
    },
    {
        "name": "Barcelona",
        "country": "Spain",
        "lat": 41.3851,
        "lng": 2.1734,
        "popularity": 92,
        "averageCost": 2200,
        "monthlyRent": 1100,
        "foodCost": 400,
        "transportCost": 110,
        "imageUrl": "https://images.unsplash.com/photo-1583422409516-2895a77efded?w=800&q=80",
        "description": "Mediterranean gem with Gaudí architecture and beaches"
    },
    {
        "name": "Tokyo",
        "country": "Japan",
        "lat": 35.6762,
        "lng": 139.6503,
        "popularity": 85,
        "averageCost": 2800,
        "monthlyRent": 1400,
        "foodCost": 500,
        "transportCost": 150,
        "imageUrl": "https://images.unsplash.com/photo-1540959733332-eab4deabeeaf?w=800&q=80",
        "description": "Futuristic metropolis blending tradition and technology"
    },
    {
        "name": "Mexico City",
        "country": "Mexico",
        "lat": 19.4326,
        "lng": -99.1332,
        "popularity": 78,
        "averageCost": 1300,
        "monthlyRent": 550,
        "foodCost": 220,
        "transportCost": 85,
        "imageUrl": "https://images.unsplash.com/photo-1518659223279-214f199dd87e?w=800&q=80",
        "description": "Vibrant capital with rich history and amazing food scene"
    },
    {
        "name": "Prague",
        "country": "Czech Republic",
        "lat": 50.0755,
        "lng": 14.4378,
        "popularity": 80,
        "averageCost": 1500,
        "monthlyRent": 680,
        "foodCost": 280,
        "transportCost": 75,
        "imageUrl": "https://images.unsplash.com/photo-1541849546-216549ae216d?w=800&q=80",
        "description": "Fairytale city with Gothic architecture and rich beer culture"
    }
]

FLIGHTS_DATA = [
    {
        "origin": "Paris",
        "airline": "Emirates",
        "price": 485.0,
        "duration": "16h 30m",
        "stops": 1,
        "departureTime": "08:45",
        "arrivalTime": "10:15+1",
        "isDirect": False
    },
    {
        "origin": "Paris",
        "airline": "TAP Air Portugal",
        "price": 95.0,
        "duration": "2h 30m",
        "stops": 0,
        "departureTime": "12:20",
        "arrivalTime": "13:50",
        "isDirect": True
    },
    {
        "origin": "Paris",
        "airline": "Thai Airways",
        "price": 520.0,
        "duration": "15h 45m",
        "stops": 1,
        "departureTime": "14:30",
        "arrivalTime": "16:15+1",
        "isDirect": False
    },
    {
        "origin": "Paris",
        "airline": "Vueling",
        "price": 78.0,
        "duration": "1h 55m",
        "stops": 0,
        "departureTime": "16:10",
        "arrivalTime": "18:05",
        "isDirect": True
    },
    {
        "origin": "Paris",
        "airline": "Air France",
        "price": 680.0,
        "duration": "12h 20m",
        "stops": 0,
        "departureTime": "10:05",
        "arrivalTime": "08:25+1",
        "isDirect": True
    }
]

COST_CATEGORIES = {
    "housing": [
        {"itemName": "Studio Apartment", "cost": 650.0},
        {"itemName": "1 Bedroom", "cost": 950.0},
        {"itemName": "Co-living Space", "cost": 480.0}
    ],
    "food": [
        {"itemName": "Local Restaurant", "cost": 12.0},
        {"itemName": "Mid-range Meal", "cost": 25.0},
        {"itemName": "Groceries (weekly)", "cost": 45.0}
    ],
    "transport": [
        {"itemName": "Monthly Pass", "cost": 60.0},
        {"itemName": "Single Ride", "cost": 1.5},
        {"itemName": "Taxi (10km)", "cost": 15.0}
    ]
}

async def seed_database():
    """Peuple la base de données avec des données initiales"""
    load_dotenv()
    db = Prisma()
    
    try:
        await db.connect()
        logger.info("✅ Connecté à la base de données")
        
        # Nettoyer la base de données
        logger.info("🧹 Nettoyage de la base de données...")
        await db.costofliving.delete_many()
        await db.flight.delete_many()
        await db.destination.delete_many()
        await db.analytics.delete_many()
        logger.info("✅ Base de données nettoyée")
        
        # Créer les destinations
        logger.info("📍 Création des destinations...")
        destinations = []
        for dest_data in DESTINATIONS_DATA:
            dest = await db.destination.create(data=dest_data)
            destinations.append(dest)
            logger.info(f"  ✓ {dest.name} créée")
        
        # Créer les vols
        logger.info("✈️ Création des vols...")
        flights_mapping = [
            ("Bali", 0),
            ("Lisbon", 1),
            ("Chiang Mai", 2),
            ("Barcelona", 3),
            ("Tokyo", 4)
        ]
        
        for dest_name, flight_idx in flights_mapping:
            dest = next(d for d in destinations if d.name == dest_name)
            flight_data = FLIGHTS_DATA[flight_idx].copy()
            flight_data["destinationId"] = dest.id
            await db.flight.create(data=flight_data)
            logger.info(f"  ✓ Vol vers {dest_name} créé")
        
        # Créer les coûts de vie
        logger.info("💰 Création des coûts de vie...")
        for dest in destinations[:4]:  # Pour les 4 premières destinations
            for category, items in COST_CATEGORIES.items():
                for item in items:
                    cost_data = {
                        "destinationId": dest.id,
                        "category": category,
                        "itemName": item["itemName"],
                        "cost": item["cost"],
                        "currency": "USD"
                    }
                    await db.costofliving.create(data=cost_data)
            logger.info(f"  ✓ Coûts pour {dest.name} créés")
        
        # Créer les analytics
        logger.info("📊 Création des analytics...")
        await db.analytics.create(data={
            "totalDestinations": len(destinations),
            "totalFlights": len(flights_mapping),
            "avgFlightPrice": sum(f["price"] for f in FLIGHTS_DATA) / len(FLIGHTS_DATA),
            "mostPopularDestination": destinations[0].name
        })
        
        logger.info("✅ Seed terminé avec succès!")
        logger.info(f"  📍 {len(destinations)} destinations créées")
        logger.info(f"  ✈️ {len(flights_mapping)} vols créés")
        logger.info(f"  💰 {len(destinations[:4]) * sum(len(items) for items in COST_CATEGORIES.values())} coûts créés")
        
    except Exception as e:
        logger.error(f"❌ Erreur lors du seed: {e}")
        raise
    finally:
        await db.disconnect()
        logger.info("🔌 Déconnexion de la base de données")

if __name__ == "__main__":
    asyncio.run(seed_database())
