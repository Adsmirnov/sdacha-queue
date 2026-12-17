/// <reference types="vitest/config" />
import react from "@vitejs/plugin-react";
import { defineConfig } from "vite";

const backend = process.env.SDACHA_BACKEND ?? "http://127.0.0.1:8000";

export default defineConfig({
  plugins: [react()],
  // vitest — unit tests of the state map only; e2e/ is run by Playwright.
  test: { include: ["src/**/*.test.ts"] },
  server: {
    port: 5173,
    strictPort: true,
    // design/ sits one level above frontend/: styles are taken from there without copying.
    fs: { allow: [".."] },
    proxy: { "/api": { target: backend, changeOrigin: false } },
  },
  preview: {
    port: 5173,
    strictPort: true,
    proxy: { "/api": { target: backend, changeOrigin: false } },
  },
});
