import { render, screen } from "@testing-library/react";
import { expect, test } from "vitest";
import { ComparisonView } from "./components/ComparisonView";
import { VerdictCard } from "./components/VerdictCard";

test("verdict card renders cache hit, borderline, gates, and six dimensions", () => {
  render(<VerdictCard verdict="GO" stability="BORDERLINE" sensitivity={{ runs: 14 }} score={72} confidence={0.8} cacheHit={true} gates={{ evidence: "pass", feasibility: "pass", safety: "pass", budget: "fail" }} scores={[]} />);
  expect(screen.getByText("GO")).toBeInTheDocument(); expect(screen.getByText("Cache hit")).toBeInTheDocument(); expect(screen.getAllByText(/BORDERLINE/)).toHaveLength(2); expect(screen.getByText(/demand pain/)).toBeInTheDocument(); expect(screen.getByText(/budget: fail/)).toBeInTheDocument();
});

test("comparison view has an honest empty state", () => { render(<ComparisonView ideas={[]} />); expect(screen.getByText("No saved ideas yet.")).toBeInTheDocument(); });

test("insufficient evidence explains provisional scores and stability", () => {
  render(<VerdictCard verdict="INSUFFICIENT EVIDENCE" stability="STABLE" score={0} confidence={0} gates={{ evidence: "fail" }} scores={[]} missingData={["Only 0 qualifying sources"]} />);
  expect(screen.getByText(/Retrieved sources may not qualify/)).toHaveTextContent("Only 0 qualifying sources");
  expect(screen.getByText(/Scores are provisional/)).toHaveTextContent("does not indicate evidence quality or confidence");
  expect(screen.getByText("Six dimensions (provisional)")).toBeInTheDocument();
});

test.each([undefined, { runs: 0 }, { runs: 3 }])("abstention does not display STABLE (%s)", sensitivity => {
  render(<VerdictCard verdict="INSUFFICIENT EVIDENCE" stability="STABLE" sensitivity={sensitivity} score={0} confidence={0} gates={{}} scores={[]} />);
  expect(screen.getAllByText("Not assessed")).toHaveLength(2);
  expect(screen.queryByText("STABLE")).not.toBeInTheDocument();
});

test.each([undefined, { runs: 0 }])("unassessed stability suppresses borderline warning (%s)", sensitivity => {
  render(<VerdictCard verdict="GO" stability="BORDERLINE" sensitivity={sensitivity} score={50} confidence={0.5} gates={{}} scores={[]} />);
  expect(screen.getByText("Not assessed")).toBeInTheDocument();
  expect(screen.queryByText(/BORDERLINE/)).not.toBeInTheDocument();
});
