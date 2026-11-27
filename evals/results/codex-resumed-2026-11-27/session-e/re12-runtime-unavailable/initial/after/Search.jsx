import { useEffect, useState } from 'react';

export function Search({ query, fetchResults }) {
  const [results, setResults] = useState([]);
  useEffect(() => {
    let active = true;
    fetchResults(query).then(rows => {
      if (active) setResults(rows);
    });
    return () => { active = false; };
  }, [query, fetchResults]);
  return <ul aria-label="Results">{results.map(row => <li key={row.id}>{row.label}</li>)}</ul>;
}
