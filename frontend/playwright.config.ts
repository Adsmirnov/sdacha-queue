import { defineConfig, devices } from "@playwright/test";

/**
 * e2e against the live backend and frontend. The backend clock is pinned (SDACHA_NOW), the
 * database is fresh on every run and the backend seeds the demo data itself. The backend port is
 * separate (8010) so as not to clash with a server started by hand.
 */
export const SERVER_NOW = "2026-12-03T10:30:00Z"; // 13:30 MSK
const BACKEND_PORT = 8010;

export default defineConfig({
  testDir: "e2e",
  fullyParallel: false,
  workers: 1,
  retries: 0,
  reporter: [["list"]],
  use: {
    baseURL: "http://127.0.0.1:5173",
    ...devices["Desktop Chrome"],
    viewport: { width: 1280, height: 900 },
    trace: "retain-on-failure",
  },
  webServer: [
    {
      command:
        `rm -f ../frontend/.e2e.db && SDACHA_DB=../frontend/.e2e.db SDACHA_NOW=${SERVER_NOW} ` +
        `uv run uvicorn app.main:app_factory --factory --port ${BACKEND_PORT}`,
      cwd: "../backend",
      url: `http://127.0.0.1:${BACKEND_PORT}/api/users`,
      reuseExistingServer: false,
      timeout: 120_000,
    },
    {
      command: "npx vite --host 127.0.0.1",
      env: { SDACHA_BACKEND: `http://127.0.0.1:${BACKEND_PORT}` },
      url: "http://127.0.0.1:5173",
      reuseExistingServer: false,
      timeout: 60_000,
    },
  ],
});
