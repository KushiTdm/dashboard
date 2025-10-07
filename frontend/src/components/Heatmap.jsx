import React, { useEffect, useRef } from 'react';
import { MapContainer, TileLayer, CircleMarker, Popup } from 'react-leaflet';
import 'leaflet/dist/leaflet.css';
import { gsap } from 'gsap';
import { mockDestinations } from '../data/mock';
import { destinationAPI } from '../services/api';
import { useAPI } from '../hooks/useAPI';
import LoadingSpinner from './LoadingSpinner';
import ErrorMessage from './ErrorMessage';
import { MapPin } from 'lucide-react';

const Heatmap = () => {
  const containerRef = useRef(null);
  const { data: destinations, loading, error, refetch } = useAPI(destinationAPI.getAll, null, []);

  useEffect(() => {
    if (containerRef.current) {
      gsap.fromTo(
        containerRef.current,
        { opacity: 0, y: 50 },
        { opacity: 1, y: 0, duration: 1.2, ease: 'power3.out' }
      );
    }
  }, []);

  const getColor = (popularity) => {
    if (popularity >= 90) return '#10b981'; // emerald-500
    if (popularity >= 80) return '#3b82f6'; // blue-500
    if (popularity >= 70) return '#f59e0b'; // amber-500
    return '#ef4444'; // red-500
  };

  const getRadius = (popularity) => {
    return (popularity / 100) * 25 + 10;
  };

  // Utiliser les données de l'API ou fallback sur mock data
  const displayDestinations = destinations || mockDestinations;

  return (
    <section id="heatmap" className="min-h-screen py-24 bg-gradient-to-b from-white to-slate-50" ref={containerRef}>
      <div className="container mx-auto px-6">
        <div className="text-center mb-12">
          <div className="inline-flex items-center gap-2 px-4 py-2 bg-emerald-100 rounded-full mb-4">
            <MapPin className="w-4 h-4 text-emerald-600" />
            <span className="text-sm font-medium text-emerald-700">Global Overview</span>
          </div>
          <h2 className="text-4xl md:text-5xl font-bold text-slate-900 mb-4">
            Popular Destinations Heatmap
          </h2>
          <p className="text-lg text-slate-600 max-w-2xl mx-auto">
            Explore the world's most sought-after travel destinations based on real-time data
          </p>
        </div>

        {loading ? (
          <LoadingSpinner message="Loading destinations..." />
        ) : error ? (
          <ErrorMessage message={error} onRetry={refetch} />
        ) : (
          <div className="bg-white rounded-2xl shadow-xl overflow-hidden border border-slate-200">
            <div className="h-[600px] relative">
              <MapContainer
                center={[20, 0]}
                zoom={2}
                className="h-full w-full"
                scrollWheelZoom={false}
              >
                <TileLayer
                  attribution='&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>'
                  url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
                />
                {displayDestinations.map((destination, index) => (
                <CircleMarker
                  key={destination.id}
                  center={[destination.lat, destination.lng]}
                  radius={getRadius(destination.popularity)}
                  fillColor={getColor(destination.popularity)}
                  color="white"
                  weight={2}
                  opacity={1}
                  fillOpacity={0.7}
                  eventHandlers={{
                    mouseover: (e) => {
                      e.target.setRadius(getRadius(destination.popularity) * 1.2);
                    },
                    mouseout: (e) => {
                      e.target.setRadius(getRadius(destination.popularity));
                    }
                  }}
                >
                  <Popup>
                    <div className="text-center p-2">
                      <h3 className="font-bold text-lg">{destination.name}</h3>
                      <p className="text-sm text-slate-600">{destination.country}</p>
                      <div className="mt-2 px-3 py-1 bg-emerald-100 rounded-full">
                        <span className="text-sm font-medium text-emerald-700">
                          Popularity: {destination.popularity}%
                        </span>
                      </div>
                    </div>
                  </Popup>
                </CircleMarker>
              ))}
            </MapContainer>
          </div>

          <div className="p-6 bg-slate-50 border-t border-slate-200">
            <div className="flex items-center justify-between flex-wrap gap-4">
              <div className="flex items-center gap-8 flex-wrap">
                <div className="flex items-center gap-2">
                  <div className="w-4 h-4 rounded-full bg-emerald-500"></div>
                  <span className="text-sm text-slate-700">90%+ popularity</span>
                </div>
                <div className="flex items-center gap-2">
                  <div className="w-4 h-4 rounded-full bg-blue-500"></div>
                  <span className="text-sm text-slate-700">80-89% popularity</span>
                </div>
                <div className="flex items-center gap-2">
                  <div className="w-4 h-4 rounded-full bg-amber-500"></div>
                  <span className="text-sm text-slate-700">70-79% popularity</span>
                </div>
                <div className="flex items-center gap-2">
                  <div className="w-4 h-4 rounded-full bg-red-500"></div>
                  <span className="text-sm text-slate-700">Below 70%</span>
                </div>
              </div>
              <div className="text-sm text-slate-500">
                {displayDestinations.length} destinations
              </div>
            </div>
          </div>
          </div>
        )}
      </div>
    </section>
  );
};

export default Heatmap;
