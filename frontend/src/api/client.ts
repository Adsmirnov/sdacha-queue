/**
 * The API client — generated from the contract only: `schema.d.ts` comes from `npm run gen`
 * (openapi-typescript over ../api/openapi.yaml), requests go through openapi-fetch.
 * There are no hand-written API types in the project (AGENTS.md).
 */
import createClient, { type Middleware } from "openapi-fetch";
import type { components, paths } from "./schema";

export type Schemas = components["schemas"];
export type User = Schemas["User"];
export type Assignment = Schemas["Assignment"];
export type Window = Schemas["Window"];
export type Slot = Schemas["Slot"];
export type Booking = Schemas["Booking"];
export type DayEntry = Schemas["DayEntry"];
export type ErrorCode = Schemas["ErrorCode"];
export type ApiError = Schemas["Error"];
export type Role = Schemas["Role"];

let currentUserId: string | null = null;

/** Course sign-in (D-12): the current user travels in the `X-User-Id` header. */
export function setCurrentUser(id: string | null): void {
  currentUserId = id;
}

const userHeader: Middleware = {
  onRequest({ request }) {
    if (currentUserId) request.headers.set("X-User-Id", currentUserId);
    return request;
  },
};

export const api = createClient<paths>({ baseUrl: "" });
api.use(userHeader);

/**
 * The moment the server computed `bookable`/`cancellable` for (contract 0.2.0, the
 * `X-Server-Time` header). The client never takes time from the browser (REG-QUEUE-2 §1.2).
 */
export function serverTimeOf(response: Response): Date | null {
  const raw = response.headers.get("X-Server-Time");
  return raw ? new Date(raw) : null;
}

/** The error body per the contract, or a synthetic INTERNAL on a network failure. */
export function asApiError(error: unknown): ApiError {
  if (error && typeof error === "object" && "code" in error) return error as ApiError;
  return { code: "INTERNAL", message: "The server did not respond" };
}
