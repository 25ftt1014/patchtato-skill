import { useEffect, useState } from 'react';

export function Search({ query, fetchResults }) {
  const [results, setResults] = useState([]);
  const [error, setError] = useState(null);
  useEffect(() => {
    let active = true;
    setError(null);

    async function loadResults() {
      try {
        const rows = await fetchResults(query);
        if (active) setResults(rows);
      } catch {
        if (active) {
          setResults([]);
          setError('Unable to load results.');
        }
      }
    }

    loadResults();
    return () => { active = false; };
  }, [query, fetchResults]);
  return <>
    {error && <p role="alert">{error}</p>}
    <ul aria-label="Results">{results.map(row => <li key={row.id}>{row.label}</li>)}</ul>
  </>;
}
