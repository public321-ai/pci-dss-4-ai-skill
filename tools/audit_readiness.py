"""
PCI DSS 4.0 Audit Readiness Calculator
Measures organizational preparedness for PCI DSS assessment.

Usage:
    from audit_readiness import AuditReadiness
    readiness = AuditReadiness()
    score = readiness.calculate(controls, evidence, testing_coverage, documentation)
"""

import json
from typing import Dict, Any, List, Optional
from dataclasses import dataclass, asdict
from datetime import datetime


@dataclass
class ReadinessScore:
    overall_score: float
    rating: str
    control_implementation_score: float
    evidence_quality_score: float
    testing_coverage_score: float
    documentation_score: float
    assessment_date: str


class AuditReadiness:
    """Calculates PCI DSS audit readiness score."""

    # Weightings
    CONTROL_WEIGHT = 0.40
    EVIDENCE_WEIGHT = 0.30
    TESTING_WEIGHT = 0.20
    DOCUMENTATION_WEIGHT = 0.10

    def __init__(self):
        self.score: Optional[ReadinessScore] = None

    def calculate(self, controls: List[Dict[str, Any]],
                  evidence: List[Dict[str, Any]],
                  testing_coverage: Dict[str, Any],
                  documentation: Dict[str, Any]) -> ReadinessScore:
        """
        Calculate overall audit readiness score.

        Args:
            controls: List of control assessments with status
            evidence: List of evidence items with strength
            testing_coverage: Dict with test completion status
            documentation: Dict with document availability

        Returns:
            ReadinessScore object
        """
        control_score = self._calculate_control_score(controls)
        evidence_score = self._calculate_evidence_score(evidence)
        testing_score = self._calculate_testing_score(testing_coverage)
        doc_score = self._calculate_documentation_score(documentation)

        overall = (
            control_score * self.CONTROL_WEIGHT +
            evidence_score * self.EVIDENCE_WEIGHT +
            testing_score * self.TESTING_WEIGHT +
            doc_score * self.DOCUMENTATION_WEIGHT
        )

        rating = self._get_rating(overall)

        self.score = ReadinessScore(
            overall_score=round(overall, 2),
            rating=rating,
            control_implementation_score=round(control_score, 2),
            evidence_quality_score=round(evidence_score, 2),
            testing_coverage_score=round(testing_score, 2),
            documentation_score=round(doc_score, 2),
            assessment_date=datetime.now().isoformat()
        )

        return self.score

    def _calculate_control_score(self, controls: List[Dict[str, Any]]) -> float:
        """Calculate control implementation score (0-100)."""
        if not controls:
            return 0.0

        total = len(controls)
        implemented = sum(1 for c in controls if c.get("status") == "Implemented")
        partial = sum(1 for c in controls if c.get("status") == "Partially Implemented")
        not_applicable = sum(1 for c in controls if c.get("status") == "Not Applicable")

        applicable = total - not_applicable
        if applicable == 0:
            return 100.0

        return ((implemented + (partial * 0.5)) / applicable) * 100

    def _calculate_evidence_score(self, evidence: List[Dict[str, Any]]) -> float:
        """Calculate evidence quality score (0-100)."""
        if not evidence:
            return 0.0

        total = len(evidence)
        strong = sum(1 for e in evidence if e.get("strength") == "Strong")
        medium = sum(1 for e in evidence if e.get("strength") == "Medium")
        weak = sum(1 for e in evidence if e.get("strength") == "Weak")
        invalid = sum(1 for e in evidence if e.get("strength") == "Invalid")

        score = (strong * 1.0 + medium * 0.6 + weak * 0.3 + invalid * 0.0) / total * 100
        return score

    def _calculate_testing_score(self, testing: Dict[str, Any]) -> float:
        """Calculate testing coverage score (0-100)."""
        required_tests = testing.get("required_tests", [])
        completed_tests = testing.get("completed_tests", [])

        if not required_tests:
            return 100.0

        return (len(completed_tests) / len(required_tests)) * 100

    def _calculate_documentation_score(self, docs: Dict[str, Any]) -> float:
        """Calculate documentation completeness score (0-100)."""
        required_docs = docs.get("required_documents", [])
        available_docs = docs.get("available_documents", [])

        if not required_docs:
            return 100.0

        return (len(available_docs) / len(required_docs)) * 100

    def _get_rating(self, score: float) -> str:
        """Determine readiness rating."""
        if score >= 90:
            return "Excellent"
        elif score >= 75:
            return "Good"
        elif score >= 60:
            return "Fair"
        elif score >= 40:
            return "Poor"
        else:
            return "Critical"

    def generate_report(self) -> Dict[str, Any]:
        """Generate readiness assessment report."""
        if not self.score:
            return {"error": "No score calculated yet"}

        return {
            "report_type": "Audit Readiness Assessment",
            "assessment_date": self.score.assessment_date,
            "overall_score": self.score.overall_score,
            "rating": self.score.rating,
            "dimensions": {
                "control_implementation": {
                    "score": self.score.control_implementation_score,
                    "weight": f"{self.CONTROL_WEIGHT*100}%",
                    "weighted_contribution": round(
                        self.score.control_implementation_score * self.CONTROL_WEIGHT, 2
                    )
                },
                "evidence_quality": {
                    "score": self.score.evidence_quality_score,
                    "weight": f"{self.EVIDENCE_WEIGHT*100}%",
                    "weighted_contribution": round(
                        self.score.evidence_quality_score * self.EVIDENCE_WEIGHT, 2
                    )
                },
                "testing_coverage": {
                    "score": self.score.testing_coverage_score,
                    "weight": f"{self.TESTING_WEIGHT*100}%",
                    "weighted_contribution": round(
                        self.score.testing_coverage_score * self.TESTING_WEIGHT, 2
                    )
                },
                "documentation": {
                    "score": self.score.documentation_score,
                    "weight": f"{self.DOCUMENTATION_WEIGHT*100}%",
                    "weighted_contribution": round(
                        self.score.documentation_score * self.DOCUMENTATION_WEIGHT, 2
                    )
                }
            },
            "recommendations": self._generate_recommendations()
        }

    def _generate_recommendations(self) -> List[str]:
        """Generate recommendations based on scores."""
        if not self.score:
            return []

        recommendations = []

        if self.score.control_implementation_score < 75:
            recommendations.append("Prioritize implementation of missing controls")
        if self.score.evidence_quality_score < 75:
            recommendations.append("Collect stronger evidence for control assessments")
        if self.score.testing_coverage_score < 75:
            recommendations.append("Complete overdue security testing")
        if self.score.documentation_score < 75:
            recommendations.append("Develop missing policies and procedures")

        if not recommendations:
            recommendations.append("Organization is ready for formal PCI DSS assessment")

        return recommendations


if __name__ == "__main__":
    # Example usage
    readiness = AuditReadiness()

    sample_controls = [
        {"control_id": "AC-001", "status": "Implemented"},
        {"control_id": "AC-002", "status": "Partially Implemented"},
        {"control_id": "AC-003", "status": "Not Implemented"}
    ]

    sample_evidence = [
        {"evidence_id": "EVI-001", "strength": "Strong"},
        {"evidence_id": "EVI-002", "strength": "Medium"},
        {"evidence_id": "EVI-003", "strength": "Weak"}
    ]

    testing_coverage = {
        "required_tests": ["Q1-ASV", "Q2-ASV", "Annual-PenTest", "Q1-Internal"],
        "completed_tests": ["Q1-ASV", "Q2-ASV", "Annual-PenTest"]
    }

    documentation = {
        "required_documents": ["Security Policy", "Network Diagram", "Data Flow", "Incident Response"],
        "available_documents": ["Security Policy", "Network Diagram"]
    }

    score = readiness.calculate(sample_controls, sample_evidence, 
                                testing_coverage, documentation)

    print(f"Overall Readiness: {score.rating} ({score.overall_score}%)")
    print(f"Control Implementation: {score.control_implementation_score}%")
    print(f"Evidence Quality: {score.evidence_quality_score}%")
    print(f"Testing Coverage: {score.testing_coverage_score}%")
    print(f"Documentation: {score.documentation_score}%")

    print("\n=== Readiness Report ===")
    print(json.dumps(readiness.generate_report(), indent=2))
