import { useEffect, useState } from "react";
import { opsApi } from "./ops.jsx";

const CARDS = [["contacted", "Contacted"], ["replied", "Replied"], ["resolved", "Resolved"], ["rescued", "Rescued"],
  ["rescued_percent", "Rescued %"], ["median_minutes", "Median minutes to resolve"]];

export default function Metrics() {
  const [m, setM] = useState(null);
  useEffect(() => {
    const load = () => opsApi("/metrics").then(setM).catch(() => {});
    load();
    const timer = setInterval(load, 15000);
    return () => clearInterval(timer);
  }, []);
  if (!m) return null;
  return (
    <section>
      <dl className="cards">{CARDS.map(([k, label]) => (
        <div key={k}><dt>{label}</dt><dd>{m[k] ?? "–"}</dd></div>))}</dl>
      <details>
        <summary>How these are counted ({m.demo_orders} of the contacted are demo test orders)</summary>
        <ul>{CARDS.map(([k, label]) => <li key={k}><b>{label}:</b> {m.definitions[k]}</li>)}</ul>
      </details>
    </section>
  );
}
