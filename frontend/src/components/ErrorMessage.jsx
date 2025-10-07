import React from 'react';
import { AlertCircle, RefreshCw } from 'lucide-react';
import { Button } from './ui/button';

const ErrorMessage = ({ message = 'Une erreur est survenue', onRetry }) => {
  return (
    <div className="flex flex-col items-center justify-center py-12 px-6">
      <div className="bg-red-50 rounded-full p-4 mb-4">
        <AlertCircle className="w-12 h-12 text-red-500" />
      </div>
      <h3 className="text-xl font-bold text-slate-900 mb-2">Oups!</h3>
      <p className="text-slate-600 text-center max-w-md mb-6">{message}</p>
      {onRetry && (
        <Button
          onClick={onRetry}
          className="flex items-center gap-2 bg-emerald-600 hover:bg-emerald-700"
        >
          <RefreshCw className="w-4 h-4" />
          Réessayer
        </Button>
      )}
    </div>
  );
};

export default ErrorMessage;
