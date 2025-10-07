import React from 'react';
import { MapPin } from 'lucide-react';

const Navbar = () => {
  return (
    <nav className="fixed top-0 left-0 right-0 z-50 bg-white/80 backdrop-blur-md border-b border-slate-200">
      <div className="container mx-auto px-6 py-4">
        <div className="flex items-center justify-between">
          <div className="flex items-center gap-3">
            <div className="p-2 bg-gradient-to-br from-emerald-400 to-teal-500 rounded-lg">
              <MapPin className="w-6 h-6 text-white" />
            </div>
            <div>
              <h1 className="text-xl font-bold text-slate-900">TravelScope</h1>
              <p className="text-xs text-slate-600">Analytics Dashboard</p>
            </div>
          </div>
          <div className="hidden md:flex items-center gap-8">
            <a href="#heatmap" className="text-sm text-slate-700 hover:text-emerald-600 transition-colors">
              Heatmap
            </a>
            <a href="#destinations" className="text-sm text-slate-700 hover:text-emerald-600 transition-colors">
              Top Destinations
            </a>
            <a href="#flights" className="text-sm text-slate-700 hover:text-emerald-600 transition-colors">
              Flights
            </a>
            <a href="#costs" className="text-sm text-slate-700 hover:text-emerald-600 transition-colors">
              Cost of Living
            </a>
          </div>
        </div>
      </div>
    </nav>
  );
};

export default Navbar;
