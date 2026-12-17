import { StrictMode } from "react";
import { createRoot } from "react-dom/client";
// The design system is the only source of styles. Imported straight from design/, no copies:
// a token changed by the designer is visible in the app at once (design/DESIGN.md).
import "../../design/tokens.css";
import "../../design/components.css";
import "./app.css";
import { App } from "./App";

createRoot(document.getElementById("root")!).render(
  <StrictMode>
    <App />
  </StrictMode>,
);
