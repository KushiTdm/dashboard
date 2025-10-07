import React, { useEffect, useRef } from 'react';
import { gsap } from 'gsap';
import { ScrollTrigger } from 'gsap/ScrollTrigger';
import { mockDestinations } from '../data/mock';
import { Camera, MapPin } from 'lucide-react';

gsap.registerPlugin(ScrollTrigger);

const DestinationImages = () => {
  const containerRef = useRef(null);
  const imagesRef = useRef([]);

  useEffect(() => {
    if (containerRef.current && imagesRef.current.length > 0) {
      gsap.fromTo(
        containerRef.current,
        { opacity: 0 },
        {
          opacity: 1,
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

      imagesRef.current.forEach((img, index) => {
        if (img) {
          gsap.fromTo(
            img,
            { opacity: 0, scale: 0.8, y: 50 },
            {
              opacity: 1,
              scale: 1,
              y: 0,
              duration: 0.8,
              delay: index * 0.1,
              ease: 'power3.out',
              scrollTrigger: {
                trigger: img,
                start: 'top 90%',
                end: 'top 60%',
                toggleActions: 'play none none reverse'
              }
            }
          );
        }
      });
    }
  }, []);

  return (
    <section className="min-h-screen py-24 bg-gradient-to-b from-slate-50 to-white" ref={containerRef}>
      <div className="container mx-auto px-6">
        <div className="text-center mb-12">
          <div className="inline-flex items-center gap-2 px-4 py-2 bg-rose-100 rounded-full mb-4">
            <Camera className="w-4 h-4 text-rose-600" />
            <span className="text-sm font-medium text-rose-700">Visual Gallery</span>
          </div>
          <h2 className="text-4xl md:text-5xl font-bold text-slate-900 mb-4">
            Destination Showcase
          </h2>
          <p className="text-lg text-slate-600 max-w-2xl mx-auto">
            Stunning imagery from the world's most beautiful travel destinations
          </p>
        </div>

        <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-6">
          {mockDestinations.map((destination, index) => (
            <div
              key={destination.id}
              ref={(el) => (imagesRef.current[index] = el)}
              className="group relative overflow-hidden rounded-2xl shadow-lg hover:shadow-2xl transition-all duration-500 cursor-pointer"
              style={{ height: index % 3 === 0 ? '400px' : '320px' }}
            >
              <div className="absolute inset-0 bg-gradient-to-t from-slate-900 via-slate-900/40 to-transparent z-10"></div>
              
              <img
                src={destination.image}
                alt={destination.name}
                className="w-full h-full object-cover transition-transform duration-700 group-hover:scale-110"
                loading="lazy"
              />

              <div className="absolute bottom-0 left-0 right-0 p-6 z-20">
                <div className="flex items-center gap-2 mb-2">
                  <MapPin className="w-4 h-4 text-white" />
                  <span className="text-sm text-white/80">{destination.country}</span>
                </div>
                <h3 className="text-2xl font-bold text-white mb-2">{destination.name}</h3>
                <div className="flex items-center gap-4 text-sm text-white/90">
                  <div className="px-3 py-1 bg-white/20 backdrop-blur-sm rounded-full">
                    Popularity: {destination.popularity}%
                  </div>
                  <div className="px-3 py-1 bg-white/20 backdrop-blur-sm rounded-full">
                    ${destination.averageCost}/mo
                  </div>
                </div>
              </div>

              <div className="absolute inset-0 bg-emerald-500/0 group-hover:bg-emerald-500/10 transition-all duration-300 z-5"></div>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
};

export default DestinationImages;
