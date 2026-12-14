import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";
import path from "node:path";

export default defineConfig({
  plugins: [react()],
  // GitHub Pages serves the site from a subpath: /<repo>/
  base: "./",
  resolve: {
    alias: {
      "@src": path.resolve(__dirname, "../src"),
    },
  },
  server: {
    fs: {
      allow: [path.resolve(__dirname, "..")],
    },
  },
  build: {
    outDir: "dist",
  },
});
