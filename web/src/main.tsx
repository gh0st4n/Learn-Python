import { StrictMode } from "react";
import { createRoot } from "react-dom/client";
import App from "./App";
import "./styles.css";
import "highlight.js/styles/github-dark.css";

const rootElement = document.getElementById("root");
if (!rootElement) {
  throw new Error("Elemen root tidak ditemukan");
}

createRoot(rootElement).render(
  <StrictMode>
    <App />
  </StrictMode>,
);
