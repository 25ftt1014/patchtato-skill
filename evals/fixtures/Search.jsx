import { useEffect, useState } from 'react';

export function Search({ query, fetchResults }) {
  const [results, setResults] = useState([]);
  useEffect(() => {
    fetchResults(query).then(setResults);
  }, [query, fetchResults]);
  return <ul aria-label="Results">{results.map(row => <li key={row.id}>{row.label}</li>)}</ul>;
}
