"""
PCI DSS 4.0 Evidence Validator
Validates audit evidence for completeness, relevance, and strength.

Usage:
    from evidence_validator import EvidenceValidator
    validator = EvidenceValidator()
    result = validator.validate(evidence_item, requirement)
"""

import json
from typing import Dict, Any, List, Optional
from dataclasses import dataclass, asdict
from datetime import datetime, timedelta


@dataclass
class ValidationResult:
    evidence_id: str
    requirement_id: str
    status: str  # Accepted, Rejected, Supplemental Required
    strength: str  # Strong, Medium, Weak, Invalid
    completeness: str  # Complete, Partial, Insufficient
    relevance: str  # Direct, Indirect, Not Relevant
    accuracy: str  # Verified, Unverified, Questionable
    issues: List[str]
    assessor_notes: str
    validation_date: str


class EvidenceValidator:
    """Validates PCI DSS audit evidence."""

    def __init__(self, assessment_period_start: Optional[str] = None,
                 assessment_period_end: Optional[str] = None):
        self.assessment_period_start = assessment_period_start
        self.assessment_period_end = assessment_period_end
        self.results: List[ValidationResult] = []

    def validate(self, evidence: Dict[str, Any], 
                 requirement: Dict[str, Any]) -> ValidationResult:
        """
        Validate a single evidence item against a requirement.

        Args:
            evidence: Evidence dictionary with keys:
                - evidence_id, type, description, source, date,
                - location, file_hash, collector
            requirement: Requirement dictionary with keys:
                - requirement_id, testing_procedures, evidence_requirements

        Returns:
            ValidationResult object
        """
        issues = []

        # Check date validity
        evidence_date = evidence.get("date", "")
        if evidence_date:
            try:
                ev_date = datetime.strptime(evidence_date, "%Y-%m-%d")
                if self.assessment_period_start and self.assessment_period_end:
                    start = datetime.strptime(self.assessment_period_start, "%Y-%m-%d")
                    end = datetime.strptime(self.assessment_period_end, "%Y-%m-%d")
                    if not (start <= ev_date <= end):
                        issues.append(f"Evidence date {evidence_date} outside assessment period")
            except ValueError:
                issues.append("Invalid evidence date format")
        else:
            issues.append("Missing evidence date")

        # Determine strength
        strength = self._assess_strength(evidence)

        # Determine completeness
        completeness = self._assess_completeness(evidence, requirement)

        # Determine relevance
        relevance = self._assess_relevance(evidence, requirement)

        # Determine accuracy
        accuracy = self._assess_accuracy(evidence)

        # Determine status
        if strength == "Invalid" or relevance == "Not Relevant":
            status = "Rejected"
        elif strength == "Weak" or completeness == "Insufficient":
            status = "Supplemental Required"
        else:
            status = "Accepted"

        result = ValidationResult(
            evidence_id=evidence["evidence_id"],
            requirement_id=requirement["requirement_id"],
            status=status,
            strength=strength,
            completeness=completeness,
            relevance=relevance,
            accuracy=accuracy,
            issues=issues,
            assessor_notes="",
            validation_date=datetime.now().isoformat()
        )

        self.results.append(result)
        return result

    def _assess_strength(self, evidence: Dict[str, Any]) -> str:
        """Assess evidence strength based on type and characteristics."""
        ev_type = evidence.get("type", "").lower()

        strong_types = ["configuration", "log", "scan report", "test result"]
        medium_types = ["screenshot", "policy", "procedure", "attestation"]

        if ev_type in strong_types:
            if evidence.get("file_hash") and evidence.get("source"):
                return "Strong"
            return "Medium"
        elif ev_type in medium_types:
            return "Medium"
        elif ev_type in ["interview notes", "verbal confirmation"]:
            return "Weak"
        else:
            return "Invalid"

    def _assess_completeness(self, evidence: Dict[str, Any], 
                             requirement: Dict[str, Any]) -> str:
        """Assess if evidence is complete for the requirement."""
        required_elements = requirement.get("evidence_requirements", [])

        if not required_elements:
            return "Complete"

        # Check if evidence description addresses required elements
        description = evidence.get("description", "").lower()
        matched = sum(1 for elem in required_elements if elem.lower() in description)

        if matched == len(required_elements):
            return "Complete"
        elif matched >= len(required_elements) / 2:
            return "Partial"
        else:
            return "Insufficient"

    def _assess_relevance(self, evidence: Dict[str, Any],
                          requirement: Dict[str, Any]) -> str:
        """Assess evidence relevance to requirement."""
        req_id = requirement["requirement_id"]
        linked_controls = evidence.get("linked_controls", [])

        if req_id in linked_controls:
            return "Direct"
        elif any(req_id.startswith(c.split(".")[0]) for c in linked_controls):
            return "Indirect"
        else:
            return "Not Relevant"

    def _assess_accuracy(self, evidence: Dict[str, Any]) -> str:
        """Assess evidence accuracy."""
        if evidence.get("file_hash"):
            return "Verified"
        elif evidence.get("source") and evidence.get("date"):
            return "Unverified"
        else:
            return "Questionable"

    def validate_batch(self, evidence_items: List[Dict[str, Any]],
                       requirements: Dict[str, Dict[str, Any]]) -> List[ValidationResult]:
        """Validate multiple evidence items."""
        results = []
        for evidence in evidence_items:
            req_id = evidence.get("control_requirement", "")
            req = requirements.get(req_id, {"requirement_id": req_id})
            results.append(self.validate(evidence, req))
        return results

    def get_validation_summary(self) -> Dict[str, Any]:
        """Return summary of validation results."""
        total = len(self.results)
        if total == 0:
            return {"total": 0}

        return {
            "total": total,
            "accepted": len([r for r in self.results if r.status == "Accepted"]),
            "rejected": len([r for r in self.results if r.status == "Rejected"]),
            "supplemental_required": len([r for r in self.results if r.status == "Supplemental Required"]),
            "strong_evidence": len([r for r in self.results if r.strength == "Strong"]),
            "medium_evidence": len([r for r in self.results if r.strength == "Medium"]),
            "weak_evidence": len([r for r in self.results if r.strength == "Weak"]),
            "invalid_evidence": len([r for r in self.results if r.strength == "Invalid"]),
            "acceptance_rate": round(
                len([r for r in self.results if r.status == "Accepted"]) / total * 100, 2
            )
        }


if __name__ == "__main__":
    # Example usage
    validator = EvidenceValidator(
        assessment_period_start="2026-01-01",
        assessment_period_end="2026-05-31"
    )

    sample_evidence = {
        "evidence_id": "EVI-001",
        "type": "Configuration",
        "description": "Firewall rule export showing inbound traffic restrictions for CDE",
        "source": "Palo Alto NGFW",
        "date": "2026-05-15",
        "location": "/evidence/firewall/fw-rules-20260515.json",
        "file_hash": "sha256:a1b2c3d4...",
        "linked_controls": ["1.2.1"]
    }

    requirement = {
        "requirement_id": "1.2.1",
        "testing_procedures": ["1.2.1.a", "1.2.1.b"],
        "evidence_requirements": ["firewall rules", "inbound traffic", "CDE"]
    }

    result = validator.validate(sample_evidence, requirement)
    print(f"Validation Result: {result.status} ({result.strength})")
    print(f"Issues: {result.issues}")
