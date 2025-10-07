import React, { useEffect, useRef } from 'react';
import { ParallaxProvider } from 'react-scroll-parallax';
import { gsap } from 'gsap';
import Navbar from '../components/Navbar';
import Heatmap from '../components/Heatmap';
import TopDestinations from '../components/TopDestinations';
import CheapestFlights from '../components/CheapestFlights';
import CostEstimator from '../components/CostEstimator';
import DestinationImages from '../components/DestinationImages';

const Dashboard = () => {
  const loaderRef = useRef(null);

  useEffect(() => {
    // Preloader animation
    if (loaderRef.current) {
      gsap.to(loaderRef.current, {
        opacity: 0,
        duration: 0.5,
        delay: 1.5,
        onComplete: () => {
          if (loaderRef.current) {
            loaderRef.current.style.display = 'none';
          }
        }
      });
    }
  }, []);

  return (
    <ParallaxProvider>
      {/* Preloader */}
      <div
        ref={loaderRef}
        className="fixed inset-0 z-50 flex items-center justify-center bg-white"
      >
        <div className="text-center">
          <div className="w-16 h-16 border-4 border-emerald-500 border-t-transparent rounded-full animate-spin mx-auto mb-4"></div>
          <p className="text-slate-600 font-medium">Loading TravelScope...</p>
        </div>
      </div>

      {/* Main Content */}
      <div className="min-h-screen bg-white">
        <Navbar />
        <main className="pt-20">
          <Heatmap />
          <TopDestinations />
          <CheapestFlights />
          <CostEstimator />
          <DestinationImages />
        </main>

        {/* Footer */}
        <footer className="bg-slate-900 text-white py-12">
          <div className="container mx-auto px-6 text-center">
            <p className="text-slate-400">
              © 2025 TravelScope Analytics. All rights reserved.
            </p>
            <p className="text-sm text-slate-500 mt-2">
              Data powered by live APIs - NomadList, Skyscanner & Numbeo
            </p>
          </div>
        </footer>
      </div>
    </ParallaxProvider>
  );
};

export default Dashboard;
