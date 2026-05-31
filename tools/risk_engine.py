"""
PCI DSS 4.0 Risk Engine
Calculates compliance risk scores using Likelihood x Impact x Control Deficiency.

Usage:
    from risk_engine import RiskEngine
    engine = RiskEngine()
    risk = engine.calculate(likelihood=4, impact=4, control_deficiency=5)
"""

import json
from typing import Dict, Any, List, Optional
from dataclasses import dataclass, asdict
from datetime import datetime


@dataclass
class RiskScore:
    risk_id: str
    requirement_id: str
    likelihood: int
    impact: int
    control_deficiency: int
    risk_score: int
    risk_rating: str
    residual_risk: Optional[int] = None
    residual_risk_rating: Optional[str] = None


class RiskEngine:
    """Calculates PCI DSS compliance risk scores."""

    # Risk rating thresholds
    CRITICAL_THRESHOLD = 100
    HIGH_THRESHOLD = 75
    MEDIUM_THRESHOLD = 40
    LOW_THRESHOLD = 10

    def __init__(self):
        self.risk_scores: List[RiskScore] = []

    def calculate(self, likelihood: int, impact: int, 
                  control_deficiency: int,
                  requirement_id: str = "",
                  risk_id: str = "") -> RiskScore:
        """
        Calculate risk score using PCI DSS formula.

        Formula: Risk = Likelihood x Impact x Control Deficiency

        Args:
            likelihood: 1-5 (1=Rare, 5=Almost Certain)
            impact: 1-5 (1=Negligible, 5=Critical)
            control_deficiency: 1-5 (1=Fully Implemented, 5=Not Implemented)
            requirement_id: Linked PCI DSS requirement
            risk_id: Unique risk identifier

        Returns:
            RiskScore object
        """
        # Validate inputs
        for name, value in [("likelihood", likelihood), ("impact", impact), 
                           ("control_deficiency", control_deficiency)]:
            if not 1 <= value <= 5:
                raise ValueError(f"{name} must be between 1 and 5, got {value}")

        score = likelihood * impact * control_deficiency
        rating = self._get_rating(score)

        risk = RiskScore(
            risk_id=risk_id or f"RISK-{datetime.now().strftime('%Y%m%d-%H%M%S')}",
            requirement_id=requirement_id,
            likelihood=likelihood,
            impact=impact,
            control_deficiency=control_deficiency,
            risk_score=score,
            risk_rating=rating
        )

        self.risk_scores.append(risk)
        return risk

    def _get_rating(self, score: int) -> str:
        """Determine risk rating from score."""
        if score >= self.CRITICAL_THRESHOLD:
            return "Critical"
        elif score >= self.HIGH_THRESHOLD:
            return "High"
        elif score >= self.MEDIUM_THRESHOLD:
            return "Medium"
        elif score >= self.LOW_THRESHOLD:
            return "Low"
        else:
            return "Informational"

    def calculate_residual(self, risk_id: str, 
                          compensating_controls_effectiveness: float) -> Optional[RiskScore]:
        """
        Calculate residual risk after applying compensating controls.

        Args:
            risk_id: Original risk identifier
            compensating_controls_effectiveness: 0.0-1.0 effectiveness rating

        Returns:
            Updated RiskScore with residual risk
        """
        risk = next((r for r in self.risk_scores if r.risk_id == risk_id), None)
        if not risk:
            return None

        # Reduce control deficiency based on compensating controls
        reduced_deficiency = max(1, round(
            risk.control_deficiency * (1 - compensating_controls_effectiveness)
        ))

        residual_score = risk.likelihood * risk.impact * reduced_deficiency
        residual_rating = self._get_rating(residual_score)

        risk.residual_risk = residual_score
        risk.residual_risk_rating = residual_rating

        return risk

    def calculate_from_finding(self, finding: Dict[str, Any]) -> RiskScore:
        """Calculate risk from a finding dictionary."""
        return self.calculate(
            likelihood=finding.get("likelihood", 3),
            impact=finding.get("impact", 3),
            control_deficiency=finding.get("control_deficiency", 3),
            requirement_id=finding.get("requirement_id", ""),
            risk_id=finding.get("finding_id", "")
        )

    def get_risk_register(self) -> List[Dict[str, Any]]:
        """Export all risk scores as dictionaries."""
        return [asdict(r) for r in self.risk_scores]

    def get_summary(self) -> Dict[str, Any]:
        """Return risk summary statistics."""
        if not self.risk_scores:
            return {"total_risks": 0}

        ratings = [r.risk_rating for r in self.risk_scores]
        scores = [r.risk_score for r in self.risk_scores]

        return {
            "total_risks": len(self.risk_scores),
            "critical": ratings.count("Critical"),
            "high": ratings.count("High"),
            "medium": ratings.count("Medium"),
            "low": ratings.count("Low"),
            "informational": ratings.count("Informational"),
            "average_score": round(sum(scores) / len(scores), 2),
            "max_score": max(scores),
            "min_score": min(scores)
        }

    def prioritize(self, top_n: int = 10) -> List[RiskScore]:
        """Return top N risks by score."""
        return sorted(self.risk_scores, key=lambda r: r.risk_score, reverse=True)[:top_n]


if __name__ == "__main__":
    # Example usage
    engine = RiskEngine()

    # Calculate risk for missing MFA
    risk1 = engine.calculate(
        likelihood=4, impact=4, control_deficiency=5,
        requirement_id="8.3.6", risk_id="RISK-001"
    )
    print(f"Risk 1: {risk1.risk_rating} ({risk1.risk_score})")

    # Calculate risk for weak firewall rules
    risk2 = engine.calculate(
        likelihood=3, impact=4, control_deficiency=3,
        requirement_id="1.2.1", risk_id="RISK-002"
    )
    print(f"Risk 2: {risk2.risk_rating} ({risk2.risk_score})")

    # Apply compensating controls
    engine.calculate_residual("RISK-001", 0.3)
    print(f"Residual Risk 1: {risk1.residual_risk_rating} ({risk1.residual_risk})")

    print("\n=== Risk Summary ===")
    print(json.dumps(engine.get_summary(), indent=2))
