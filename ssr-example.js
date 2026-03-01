// ssr-example.js
import React from "react";

// Rendered on the server — no client hydration required
export function NewsSSR({ serverTime }) {
  // No JSX – use React.createElement
  return React.createElement("h1", null, `SSR Rendered at: ${serverTime}`);
}