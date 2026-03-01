# BBC Green Architecture – SSR vs Hydration (Demo Source Code)

This project contains simple demonstration files showing the difference between:
- A hydration-heavy SPA (Single Page Application)
- A lightweight SSR (Server-Side Rendering) architecture

These examples support the research project:  
**“Reducing the Carbon Footprint of Digital Services – The BBC Case Study.”**

## Files Included

### 1. `spa-example.js`
Shows a simple React hydration example where the browser executes JavaScript to render the page.

### 2. `ssr-example.js`
Shows a React component rendered on the server before being sent to the client.

### 3. `server.js`
A mock SSR rendering function using `renderToString`.

### 4. `dataset.json`
Contains approximate model values used in the presentation (CPU ms, bundle size, API calls).

These files are *conceptual demonstrations* and do not represent official BBC code.