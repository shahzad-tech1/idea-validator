import { defineConfig, loadEnv } from "vite";
import react from "@vitejs/plugin-react";

export default defineConfig(({ mode }) => ({
  plugins: [react()],
  server: {
    proxy: Object.fromEntries(
      ["/auth", "/profile", "/discover", "/validate", "/runs", "/ideas", "/compare", "/metrics", "/ops"].map(path =>
        [path, { target: loadEnv(mode, ".", "VITE_").VITE_GATEWAY_URL || "http://127.0.0.1:8000", changeOrigin: true }]),
    ),
  },
}));
