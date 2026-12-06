"""M3 debate bookkeeping: tallies M12-accepted claims and applies the elimination rule."""

from __future__ import annotations

from dataclasses import dataclass, field

from services.agentic.contracts import Candidate, ClaimRuling, DebateClaim

MAX_ROUNDS = 3
MAX_SURVIVORS = 3


@dataclass
class Tally:
    gaps: int = 0
    objections: set[str] = field(default_factory=set)
    rebutted: set[str] = field(default_factory=set)

    @property
    def unresolved(self) -> int:
        return len(self.objections - self.rebutted)


@dataclass
class DebateState:
    candidates: list[Candidate]
    claims: list[DebateClaim] = field(default_factory=list)
    accepted: list[DebateClaim] = field(default_factory=list)
    rejected: list[tuple[DebateClaim, str]] = field(default_factory=list)
    defeated: dict[str, str] = field(default_factory=dict)
    tallies: dict[str, Tally] = field(default_factory=dict)
    rounds: int = 0

    def __post_init__(self) -> None:
        self.tallies = {candidate.candidate_id: Tally() for candidate in self.candidates}

    @property
    def active(self) -> list[Candidate]:
        return [c for c in self.candidates if c.candidate_id not in self.defeated]

    def record(self, round_number: int, claims: list[DebateClaim], rulings: list[ClaimRuling]) -> int:
        """Apply one round of rulings; return the number of newly accepted claims."""
        verdicts = {ruling.claim_id: ruling for ruling in rulings}
        if set(verdicts) != {claim.claim_id for claim in claims}:
            raise ValueError("critic must rule on every claim exactly once")
        self.rounds = round_number
        accepted_now = 0
        for claim in claims:
            self.claims.append(claim)
            ruling = verdicts[claim.claim_id]
            if not ruling.accepted:
                self.rejected.append((claim, ruling.reason))
                continue
            accepted_now += 1
            self.accepted.append(claim)
            tally = self.tallies[claim.candidate_id]
            if claim.kind == "gap":
                tally.gaps += 1
            elif claim.kind == "objection":
                tally.objections.add(claim.claim_id)
            elif claim.responds_to:
                tally.rebutted.add(claim.responds_to)
        self._eliminate(round_number)
        return accepted_now

    def _eliminate(self, round_number: int) -> None:
        """Defeat: two or more unanswered objections outnumbering verified gaps, or no
        verified gap after the second round."""
        for candidate in self.active:
            tally = self.tallies[candidate.candidate_id]
            if tally.unresolved >= 2 and tally.unresolved > tally.gaps:
                self.defeated[candidate.candidate_id] = (
                    f"round {round_number}: {tally.unresolved} unanswered accepted objections vs "
                    f"{tally.gaps} verified gaps")
            elif round_number >= 2 and tally.gaps == 0:
                self.defeated[candidate.candidate_id] = f"round {round_number}: no verified unmet need"

    def survivors(self) -> list[Candidate]:
        ranked = sorted(self.active, key=lambda c: (-(self.tallies[c.candidate_id].gaps
                                                     - self.tallies[c.candidate_id].unresolved),
                                                    -self.tallies[c.candidate_id].gaps, c.candidate_id))
        return ranked[:MAX_SURVIVORS]

    def summary(self) -> dict[str, object]:
        return {
            "rounds": self.rounds,
            "claims": len(self.claims),
            "accepted": len(self.accepted),
            "rejected": len(self.rejected),
            "defeated": [{"candidate_id": cid, "reason": reason} for cid, reason in self.defeated.items()],
            "tallies": {cid: {"gaps": t.gaps, "objections": len(t.objections), "rebutted": len(t.rebutted)}
                        for cid, t in self.tallies.items()},
        }
