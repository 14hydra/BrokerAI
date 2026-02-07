import { useEffect, useState } from "react";

export default function Home() {
  const [emails, setEmails] = useState([]);

  useEffect(() => {
    fetch("http://localhost:8000/emails")
      .then(res => res.json())
      .then(setEmails);
  }, []);

  return (
    <div style={{ padding: 20 }}>
      <h1>Freight Email Command Center</h1>

      {emails.map(e => (
        <div key={e.id} style={{ border: "1px solid #ccc", marginBottom: 10, padding: 10 }}>
          <strong>{e.subject}</strong>
          <p>Rate: {e.rate}</p>
          <p>Equipment: {e.equipment}</p>
          <p>Pickup: {e.pickup}</p>
          <p>Dropoff: {e.dropoff}</p>
        </div>
      ))}
    </div>
  );
}
