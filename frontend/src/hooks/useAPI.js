import { useState, useEffect } from 'react';

export const useAPI = (apiFunction, params = null, dependencies = []) => {
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    let isMounted = true;

    const fetchData = async () => {
      try {
        setLoading(true);
        setError(null);
        
        const result = params ? await apiFunction(params) : await apiFunction();
        
        if (isMounted) {
          setData(result.data || result);
          setError(null);
        }
      } catch (err) {
        if (isMounted) {
          setError(err.message || 'Une erreur est survenue');
          setData(null);
        }
      } finally {
        if (isMounted) {
          setLoading(false);
        }
      }
    };

    fetchData();

    return () => {
      isMounted = false;
    };
  }, dependencies);

  const refetch = async () => {
    try {
      setLoading(true);
      setError(null);
      const result = params ? await apiFunction(params) : await apiFunction();
      setData(result.data || result);
      return result;
    } catch (err) {
      setError(err.message || 'Une erreur est survenue');
      throw err;
    } finally {
      setLoading(false);
    }
  };

  return { data, loading, error, refetch };
};
