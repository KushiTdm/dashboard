import React, { useEffect, useRef } from 'react';
import { gsap } from 'gsap';
import { ScrollTrigger } from 'gsap/ScrollTrigger';
import { mockFlights } from '../data/mock';
import { Plane, Clock, DollarSign } from 'lucide-react';

gsap.registerPlugin(ScrollTrigger);

const CheapestFlights = () => {
  const containerRef = useRef(null);

  useEffect(() => {
    if (containerRef.current) {
      gsap.fromTo(
        containerRef.current,
        { opacity: 0, x: -100 },
        {
          opacity: 1,
          x: 0,
          duration: 1,
          ease: 'power3.out',
          scrollTrigger: {
            trigger: containerRef.current,
            start: 'top 80%',
            end: 'top 50%',
            toggleActions: 'play none none reverse'
          }
        }
      );
    }
  }, []);

  const sortedFlights = [...mockFlights].sort((a, b) => a.price - b.price);

  return (
    <section id="flights" className="min-h-screen py-24 bg-gradient-to-b from-slate-50 to-white" ref={containerRef}>
      <div className="container mx-auto px-6">
        <div className="text-center mb-12">
          <div className="inline-flex items-center gap-2 px-4 py-2 bg-sky-100 rounded-full mb-4">
            <Plane className="w-4 h-4 text-sky-600" />
            <span className="text-sm font-medium text-sky-700">Best Deals</span>
          </div>
          <h2 className="text-4xl md:text-5xl font-bold text-slate-900 mb-4">
            Cheapest Flights from Paris
          </h2>
          <p className="text-lg text-slate-600 max-w-2xl mx-auto">
            Find the best flight deals to your favorite destinations
          </p>
        </div>

        <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-6">
          {sortedFlights.map((flight, index) => (
            <div
              key={flight.id}
              className="bg-white rounded-2xl shadow-lg p-6 border border-slate-200 hover:shadow-2xl hover:scale-105 transition-all duration-300 cursor-pointer"
              style={{
                animation: `fadeInUp 0.6s ease-out ${index * 0.1}s both`
              }}
            >
              <div className="flex items-center justify-between mb-4">
                <div className="flex items-center gap-2">
                  <div className="p-2 bg-sky-100 rounded-lg">
                    <Plane className="w-5 h-5 text-sky-600" />
                  </div>
                  <span className="text-sm font-medium text-slate-700">{flight.airline}</span>
                </div>
                {flight.stops === 0 && (
                  <span className="px-2 py-1 bg-emerald-100 text-emerald-700 text-xs font-medium rounded-full">
                    Direct
                  </span>
                )}
              </div>

              <div className="mb-4">
                <div className="flex items-center justify-between mb-2">
                  <span className="text-sm text-slate-600">{flight.origin}</span>
                  <div className="flex-1 mx-3 border-t-2 border-dashed border-slate-300"></div>
                  <span className="text-sm text-slate-600">{flight.destination}</span>
                </div>
                <div className="flex items-center justify-between text-xs text-slate-500">
                  <span>{flight.departureTime}</span>
                  <span>{flight.arrivalTime}</span>
                </div>
              </div>

              <div className="flex items-center gap-4 mb-4 text-sm text-slate-600">
                <div className="flex items-center gap-1">
                  <Clock className="w-4 h-4" />
                  <span>{flight.duration}</span>
                </div>
                <div className="px-2 py-1 bg-slate-100 rounded text-xs">
                  {flight.stops === 0 ? 'Non-stop' : `${flight.stops} stop${flight.stops > 1 ? 's' : ''}`}
                </div>
              </div>

              <div className="pt-4 border-t border-slate-200">
                <div className="flex items-center justify-between">
                  <div className="flex items-center gap-1 text-slate-600">
                    <DollarSign className="w-4 h-4" />
                    <span className="text-sm">Price</span>
                  </div>
                  <div className="text-3xl font-bold text-sky-600">${flight.price}</div>
                </div>
              </div>

              <button className="w-full mt-4 py-3 bg-gradient-to-r from-sky-500 to-blue-600 text-white font-medium rounded-lg hover:from-sky-600 hover:to-blue-700 transition-all duration-300 shadow-md hover:shadow-lg">
                Book Now
              </button>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
};

export default CheapestFlights;
