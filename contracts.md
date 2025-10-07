# Travel & Booking Analytics Dashboard - API Integration Contracts

## Current Status
Frontend is complete with **mock data** from `/app/frontend/src/data/mock.js`. All UI components are functional and tested.

---

## Mock Data Sources (Currently Used)

### 1. **mockDestinations** (8 destinations)
- Used in: Heatmap, TopDestinations, CostEstimator, DestinationImages
- Fields: id, name, country, lat, lng, popularity, averageCost, monthlyRent, foodCost, transportCost, image

### 2. **mockFlights** (5 flights)
- Used in: CheapestFlights
- Fields: id, destination, origin, airline, price, duration, stops, departureTime, arrivalTime

### 3. **mockCostBreakdown**
- Currently NOT used in the frontend (can be removed or used for future features)

---

## API Integration Plan

### Phase 1: NomadList API (Already Public - No Key Required)
**Endpoint**: `https://nomadlist.com/api/v2/list/cities`

**Backend Route**: `GET /api/destinations`
- Fetch real destination data from NomadList
- Map API response to our data structure
- Include: name, country, coordinates, cost of living breakdown

**Frontend Changes**:
- Update `Heatmap.jsx`, `TopDestinations.jsx`, `CostEstimator.jsx`, `DestinationImages.jsx`
- Replace `mockDestinations` with API call to `/api/destinations`
- Use `useFetch` hook for data fetching

---

### Phase 2: Unsplash API (Free with Registration)
**Endpoint**: `https://api.unsplash.com/search/photos`

**Backend Route**: `GET /api/images/:destination`
- Fetch high-quality destination images
- Cache images to reduce API calls
- Return image URLs for each destination

**Frontend Changes**:
- Update `DestinationImages.jsx` to fetch from `/api/images/:destination`
- Keep fallback to current Unsplash URLs if API fails

---

### Phase 3: Flight API (Requires API Key - Currently Mocked)
**Options**: Skyscanner via RapidAPI or Amadeus API

**Backend Route**: `GET /api/flights?origin=Paris`
- Fetch real-time flight prices
- Sort by price (cheapest first)
- Return top 5 cheapest flights

**Frontend Changes**:
- Update `CheapestFlights.jsx` to fetch from `/api/flights?origin=Paris`
- Keep mock data as fallback

---

### Phase 4: Numbeo API (Requires Free API Key - Currently Mocked)
**Endpoint**: `https://www.numbeo.com/api/`

**Backend Route**: `GET /api/cost-of-living/:city`
- Fetch cost of living data (rent, food, transport)
- Aggregate data for popular destinations
- Return formatted cost breakdown

**Frontend Changes**:
- Can be integrated with NomadList data or kept separate
- Update `CostEstimator.jsx` to show real-time cost data

---

## Backend Implementation Checklist

### 1. Create API Service Layer
```
/app/backend/services/
├── nomadlist_service.py
├── unsplash_service.py
├── flights_service.py (when API key available)
└── numbeo_service.py (when API key available)
```

### 2. Create API Routes
```
/app/backend/routes/
├── destinations.py
├── images.py
├── flights.py
└── costs.py
```

### 3. Environment Variables (.env)
```
UNSPLASH_API_KEY=your_key_here (when available)
RAPIDAPI_KEY=your_key_here (for Skyscanner - when available)
NUMBEO_API_KEY=your_key_here (when available)
```

### 4. Caching Strategy
- Use Redis or simple in-memory cache for NomadList data (refresh every 24 hours)
- Cache Unsplash images (refresh weekly)
- Cache flight data (refresh every 6 hours)

---

## Frontend Integration Steps

1. **Replace mock imports** with API calls using `useFetch` hook
2. **Add loading states** for each component
3. **Add error handling** with fallback to mock data
4. **Test each API integration** individually
5. **Optimize re-renders** with React.memo where needed

---

## Testing Strategy

### Backend Testing
- Test each API endpoint independently
- Verify data transformation from external APIs
- Test error handling and fallbacks

### Frontend Testing
- Test loading states
- Test error states
- Test data rendering with real API responses
- Test fallback to mock data

---

## Priority Order for API Integration

1. **High Priority**: NomadList API (free, no key needed)
2. **Medium Priority**: Unsplash API (free with key)
3. **Low Priority**: Skyscanner/Flight API (requires paid key or RapidAPI subscription)
4. **Low Priority**: Numbeo API (requires registration)

---

## Notes
- All components are currently working with mock data
- No breaking changes when integrating APIs
- Graceful degradation to mock data if API fails
- All GSAP animations and parallax effects are already implemented
