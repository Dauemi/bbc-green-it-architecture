import React, { useState, useEffect } from "react";

export default function NewsSPA() {
  const [timestamp, setTimestamp] = useState("");

  // Hydration — executed entirely in the browser
  useEffect(() => {
    setTimestamp(new Date().toISOString());
  }, []);

  return <h1>SPA Rendered at: {timestamp}</h1>;
}