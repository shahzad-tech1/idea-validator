import { beforeEach, expect, test } from "vitest";
import { apiBaseUrl, apiUrl } from "./api";

beforeEach(() => { window.__APP_CONFIG__ = { M1_API_BASE_URL: "https://api.example.test/" }; });

test("reads API address at runtime and normalizes trailing slash", () => {
  expect(apiBaseUrl()).toBe("https://api.example.test");
  expect(apiUrl("/profile")).toBe("https://api.example.test/profile");
});

test("treats the unexpanded development placeholder as same origin", () => {
  window.__APP_CONFIG__ = { M1_API_BASE_URL: "__M1_API_BASE_URL__" };
  expect(apiUrl("/profile")).toBe("/profile");
});
