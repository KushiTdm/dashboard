import React, { useEffect, useRef } from 'react';
import { gsap } from 'gsap';
import { ScrollTrigger } from 'gsap/ScrollTrigger';
import { ParallaxBanner } from 'react-scroll-parallax';
import { mockDestinations } from '../data/mock';
import { Home, Utensils, Car, DollarSign } from 'lucide-react';

gsap.registerPlugin(ScrollTrigger);

const CostEstimator = () => {
  const containerRef = useRef(null);

  useEffect(() => {
    if (containerRef.current) {
      gsap.fromTo(
        containerRef.current,
        { opacity: 0, scale: 0.9 },
        {
          opacity: 1,
          scale: 1,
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

  const topDestinations = [...mockDestinations]
    .sort((a, b) => b.popularity - a.popularity)
    .slice(0, 4);

  return (
    <section id="costs" className="min-h-screen py-24 bg-white" ref={containerRef}>
      <div className="container mx-auto px-6">
        <div className="text-center mb-12">
          <div className="inline-flex items-center gap-2 px-4 py-2 bg-amber-100 rounded-full mb-4">
            <DollarSign className="w-4 h-4 text-amber-600" />
            <span className="text-sm font-medium text-amber-700">Budget Planning</span>
          </div>
          <h2 className="text-4xl md:text-5xl font-bold text-slate-900 mb-4">
            Average Cost of Living
          </h2>
          <p className="text-lg text-slate-600 max-w-2xl mx-auto">
            Compare monthly expenses across popular destinations
          </p>
        </div>

        <div className="grid md:grid-cols-2 lg:grid-cols-4 gap-6">
          {topDestinations.map((destination, index) => (
            <div
              key={destination.id}
              className="bg-gradient-to-br from-white to-slate-50 rounded-2xl shadow-xl p-6 border border-slate-200 hover:shadow-2xl transition-all duration-300 hover:scale-105 cursor-pointer"
              style={{
                animation: `fadeInUp 0.6s ease-out ${index * 0.15}s both`
              }}
            >
              <div className="mb-4">
                <h3 className="text-2xl font-bold text-slate-900 mb-1">{destination.name}</h3>
                <p className="text-sm text-slate-600">{destination.country}</p>
              </div>

              <div className="mb-6">
                <div className="text-4xl font-bold text-emerald-600 mb-1">
                  ${destination.averageCost}
                </div>
                <div className="text-xs text-slate-500">per month</div>
              </div>

              <div className="space-y-4">
                <div className="flex items-start gap-3 p-3 bg-white rounded-lg border border-slate-100">
                  <div className="p-2 bg-blue-100 rounded-lg">
                    <Home className="w-4 h-4 text-blue-600" />
                  </div>
                  <div className="flex-1">
                    <div className="text-xs text-slate-600 mb-1">Housing</div>
                    <div className="font-bold text-slate-900">${destination.monthlyRent}</div>
                  </div>
                </div>

                <div className="flex items-start gap-3 p-3 bg-white rounded-lg border border-slate-100">
                  <div className="p-2 bg-orange-100 rounded-lg">
                    <Utensils className="w-4 h-4 text-orange-600" />
                  </div>
                  <div className="flex-1">
                    <div className="text-xs text-slate-600 mb-1">Food</div>
                    <div className="font-bold text-slate-900">${destination.foodCost}</div>
                  </div>
                </div>

                <div className="flex items-start gap-3 p-3 bg-white rounded-lg border border-slate-100">
                  <div className="p-2 bg-purple-100 rounded-lg">
                    <Car className="w-4 h-4 text-purple-600" />
                  </div>
                  <div className="flex-1">
                    <div className="text-xs text-slate-600 mb-1">Transport</div>
                    <div className="font-bold text-slate-900">${destination.transportCost}</div>
                  </div>
                </div>
              </div>

              <div className="mt-6 pt-4 border-t border-slate-200">
                <div className="flex items-center justify-between text-sm">
                  <span className="text-slate-600">Affordability</span>
                  <div className="flex gap-1">
                    {[...Array(3)].map((_, i) => (
                      <div
                        key={i}
                        className={`w-2 h-2 rounded-full ${
                          destination.averageCost < 1500
                            ? 'bg-emerald-500'
                            : destination.averageCost < 2000
                            ? i < 2
                              ? 'bg-amber-500'
                              : 'bg-slate-300'
                            : 'bg-red-500'
                        }`}
                      />
                    ))}
                  </div>
                </div>
              </div>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
};

export default CostEstimator;
