import { render, screen } from "@testing-library/react";
import { expect, test } from "vitest";
import { ComparisonView } from "./components/ComparisonView";
import { VerdictCard } from "./components/VerdictCard";

test("verdict card renders cache hit, borderline, gates, and six dimensions", () => {
  render(<VerdictCard verdict="GO" stability="BORDERLINE" score={72} confidence={0.8} cacheHit={true} gates={{ evidence: "pass", feasibility: "pass", safety: "pass", budget: "fail" }} scores={[]} />);
  expect(screen.getByText("GO")).toBeInTheDocument(); expect(screen.getByText("Cache hit")).toBeInTheDocument(); expect(screen.getByText(/BORDERLINE/)).toBeInTheDocument(); expect(screen.getByText(/demand pain/)).toBeInTheDocument(); expect(screen.getByText(/budget: fail/)).toBeInTheDocument();
});

test("comparison view has an honest empty state", () => { render(<ComparisonView ideas={[]} />); expect(screen.getByText("No saved ideas yet.")).toBeInTheDocument(); });
