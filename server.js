import express from "express";
import React from "react";
import { renderToString } from "react-dom/server";
import { NewsSSR } from "./ssr-example.js";
import dataset from "./dataset.json" with { type: "json" };

const app = express();

app.get("/", (req, res) => {
  const html = renderToString(
    React.createElement(NewsSSR, {
      serverTime: new Date().toISOString(),
    })
  );

  res.send(`
    <!DOCTYPE html>
    <html>
      <head><title>SSR Demo</title></head>
      <body>${html}</body>
    </html>
  `);
});

app.listen(3000, () => {
  console.log("SSR server running on http://localhost:3000");
});