// Mock data for Travel & Booking Analytics Dashboard

export const mockDestinations = [
  {
    id: 1,
    name: "Bali",
    country: "Indonesia",
    lat: -8.3405,
    lng: 115.092,
    popularity: 95,
    averageCost: 1200,
    monthlyRent: 450,
    foodCost: 180,
    transportCost: 80,
    image: "https://images.unsplash.com/photo-1537996194471-e657df975ab4?w=800&q=80"
  },
  {
    id: 2,
    name: "Lisbon",
    country: "Portugal",
    lat: 38.7223,
    lng: -9.1393,
    popularity: 88,
    averageCost: 1800,
    monthlyRent: 850,
    foodCost: 320,
    transportCost: 90,
    image: "https://images.unsplash.com/photo-1555881400-74d7acaacd8b?w=800&q=80"
  },
  {
    id: 3,
    name: "Chiang Mai",
    country: "Thailand",
    lat: 18.7883,
    lng: 98.9853,
    popularity: 82,
    averageCost: 900,
    monthlyRent: 350,
    foodCost: 150,
    transportCost: 60,
    image: "https://images.unsplash.com/photo-1598971639876-e3c5c85d1d3e?w=800&q=80"
  },
  {
    id: 4,
    name: "Medellín",
    country: "Colombia",
    lat: 6.2442,
    lng: -75.5812,
    popularity: 75,
    averageCost: 1100,
    monthlyRent: 420,
    foodCost: 200,
    transportCost: 70,
    image: "https://images.unsplash.com/photo-1568632234157-ce7aecd03d0d?w=800&q=80"
  },
  {
    id: 5,
    name: "Barcelona",
    country: "Spain",
    lat: 41.3851,
    lng: 2.1734,
    popularity: 92,
    averageCost: 2200,
    monthlyRent: 1100,
    foodCost: 400,
    transportCost: 110,
    image: "https://images.unsplash.com/photo-1583422409516-2895a77efded?w=800&q=80"
  },
  {
    id: 6,
    name: "Tokyo",
    country: "Japan",
    lat: 35.6762,
    lng: 139.6503,
    popularity: 85,
    averageCost: 2800,
    monthlyRent: 1400,
    foodCost: 500,
    transportCost: 150,
    image: "https://images.unsplash.com/photo-1540959733332-eab4deabeeaf?w=800&q=80"
  },
  {
    id: 7,
    name: "Mexico City",
    country: "Mexico",
    lat: 19.4326,
    lng: -99.1332,
    popularity: 78,
    averageCost: 1300,
    monthlyRent: 550,
    foodCost: 220,
    transportCost: 85,
    image: "https://images.unsplash.com/photo-1518659223279-214f199dd87e?w=800&q=80"
  },
  {
    id: 8,
    name: "Prague",
    country: "Czech Republic",
    lat: 50.0755,
    lng: 14.4378,
    popularity: 80,
    averageCost: 1500,
    monthlyRent: 680,
    foodCost: 280,
    transportCost: 75,
    image: "https://images.unsplash.com/photo-1541849546-216549ae216d?w=800&q=80"
  }
];

export const mockFlights = [
  {
    id: 1,
    destination: "Bali",
    origin: "Paris",
    airline: "Emirates",
    price: 485,
    duration: "16h 30m",
    stops: 1,
    departureTime: "08:45",
    arrivalTime: "10:15+1"
  },
  {
    id: 2,
    destination: "Lisbon",
    origin: "Paris",
    airline: "TAP Air Portugal",
    price: 95,
    duration: "2h 30m",
    stops: 0,
    departureTime: "12:20",
    arrivalTime: "13:50"
  },
  {
    id: 3,
    destination: "Chiang Mai",
    origin: "Paris",
    airline: "Thai Airways",
    price: 520,
    duration: "15h 45m",
    stops: 1,
    departureTime: "14:30",
    arrivalTime: "16:15+1"
  },
  {
    id: 4,
    destination: "Barcelona",
    origin: "Paris",
    airline: "Vueling",
    price: 78,
    duration: "1h 55m",
    stops: 0,
    departureTime: "16:10",
    arrivalTime: "18:05"
  },
  {
    id: 5,
    destination: "Tokyo",
    origin: "Paris",
    airline: "Air France",
    price: 680,
    duration: "12h 20m",
    stops: 0,
    departureTime: "10:05",
    arrivalTime: "08:25+1"
  }
];

export const mockCostBreakdown = {
  housing: [
    { category: "Studio Apartment", cost: 650 },
    { category: "1 Bedroom", cost: 950 },
    { category: "Co-living Space", cost: 480 }
  ],
  food: [
    { category: "Local Restaurant", cost: 12 },
    { category: "Mid-range Meal", cost: 25 },
    { category: "Groceries (weekly)", cost: 45 }
  ],
  transport: [
    { category: "Monthly Pass", cost: 60 },
    { category: "Single Ride", cost: 1.5 },
    { category: "Taxi (10km)", cost: 15 }
  ]
};
