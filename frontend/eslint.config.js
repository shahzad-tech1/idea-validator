import eslint from "@eslint/js";
import tseslint from "typescript-eslint";

export default tseslint.config(
  eslint.configs.recommended,
  ...tseslint.configs.recommended,
  { ignores: ["dist/**"] },
  { files: ["public/config.js"], languageOptions: { globals: { window: "readonly" } } },
);
