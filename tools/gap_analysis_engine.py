"""
PCI DSS 4.0 Gap Analysis Engine
Identifies missing controls and control deficiencies against PCI DSS requirements.

Usage:
    from gap_analysis_engine import GapAnalysisEngine
    engine = GapAnalysisEngine()
    gaps = engine.analyze(controls, requirements, evidence)
"""

import json
from typing import Dict, Any, List, Optional
from dataclasses import dataclass, asdict
from datetime import datetime


@dataclass
class GapFinding:
    gap_id: str
    requirement_id: str
    requirement_text: str
    gap_type: str  # Missing Control, Control Deficiency, Evidence Gap, Scope Gap, Process Gap
    severity: str  # Critical, High, Medium, Low, Informational
    description: str
    affected_systems: List[str]
    root_cause: str
    risk_rating: str
    risk_score: int
    business_impact: str
    remediation: str
    remediation_complexity: str
    estimated_effort: str
    owner: str
    target_date: str
    compensating_controls: Optional[str]
    cc_effectiveness: Optional[str]
    status: str


class GapAnalysisEngine:
    """Identifies PCI DSS control gaps and deficiencies."""

    def __init__(self):
        self.gaps: List[GapFinding] = []
        self.gap_counter = 0

    def analyze(self, controls: List[Dict[str, Any]],
                requirements: List[Dict[str, Any]],
                evidence: List[Dict[str, Any]]) -> List[GapFinding]:
        """
        Perform gap analysis comparing controls to requirements.

        Args:
            controls: List of implemented controls
            requirements: List of PCI DSS requirements
            evidence: List of evidence items

        Returns:
            List of GapFinding objects
        """
        self.gaps = []

        for req in requirements:
            req_id = req["requirement_id"]
            req_text = req.get("requirement_text", "")

            # Find controls addressing this requirement
            matching_controls = [
                c for c in controls 
                if req_id in c.get("addresses_requirements", [])
            ]

            # Find evidence for this requirement
            matching_evidence = [
                e for e in evidence
                if e.get("control_requirement") == req_id
            ]

            if not matching_controls:
                # Missing control
                self._add_gap(
                    req_id=req_id,
                    req_text=req_text,
                    gap_type="Missing Control",
                    severity="High",
                    description=f"No control implemented for requirement {req_id}",
                    affected_systems=req.get("affected_systems", []),
                    root_cause="Control not implemented",
                    risk_rating="High",
                    risk_score=75,
                    remediation=f"Implement controls to address {req_id}",
                    complexity="Medium"
                )
            else:
                # Check control effectiveness
                for control in matching_controls:
                    self._assess_control(control, req, matching_evidence)

        return self.gaps

    def _assess_control(self, control: Dict[str, Any], 
                        requirement: Dict[str, Any],
                        evidence: List[Dict[str, Any]]) -> None:
        """Assess individual control for deficiencies."""
        req_id = requirement["requirement_id"]
        req_text = requirement.get("requirement_text", "")

        # Check evidence sufficiency
        if not evidence:
            self._add_gap(
                req_id=req_id,
                req_text=req_text,
                gap_type="Evidence Gap",
                severity="Medium",
                description=f"Control {control['control_id']} claims to address {req_id} but no evidence provided",
                affected_systems=control.get("affected_systems", []),
                root_cause="Missing evidence",
                risk_rating="Medium",
                risk_score=50,
                remediation=f"Provide evidence for control {control['control_id']}",
                complexity="Low"
            )
            return

        # Check evidence strength
        weak_evidence = [e for e in evidence if e.get("strength") in ["Weak", "Invalid"]]
        if weak_evidence and len(weak_evidence) == len(evidence):
            self._add_gap(
                req_id=req_id,
                req_text=req_text,
                gap_type="Control Deficiency",
                severity="Medium",
                description=f"Control {control['control_id']} has only weak/invalid evidence",
                affected_systems=control.get("affected_systems", []),
                root_cause="Insufficient evidence quality",
                risk_rating="Medium",
                risk_score=45,
                remediation=f"Provide stronger evidence for control {control['control_id']}",
                complexity="Low"
            )

        # Check control coverage
        coverage = control.get("coverage_percentage", 0)
        if coverage < 50:
            self._add_gap(
                req_id=req_id,
                req_text=req_text,
                gap_type="Control Deficiency",
                severity="High",
                description=f"Control {control['control_id']} has insufficient coverage ({coverage}%)",
                affected_systems=control.get("affected_systems", []),
                root_cause="Control partially implemented",
                risk_rating="High",
                risk_score=80,
                remediation=f"Expand control {control['control_id']} to fully cover {req_id}",
                complexity="High"
            )
        elif coverage < 80:
            self._add_gap(
                req_id=req_id,
                req_text=req_text,
                gap_type="Control Deficiency",
                severity="Medium",
                description=f"Control {control['control_id']} has partial coverage ({coverage}%)",
                affected_systems=control.get("affected_systems", []),
                root_cause="Control partially implemented",
                risk_rating="Medium",
                risk_score=60,
                remediation=f"Expand control {control['control_id']} coverage for {req_id}",
                complexity="Medium"
            )

    def _add_gap(self, req_id: str, req_text: str, gap_type: str,
                 severity: str, description: str, affected_systems: List[str],
                 root_cause: str, risk_rating: str, risk_score: int,
                 remediation: str, complexity: str) -> None:
        """Add a gap finding to the results."""
        self.gap_counter += 1
        gap = GapFinding(
            gap_id=f"GAP-{datetime.now().strftime('%Y')}-{self.gap_counter:03d}",
            requirement_id=req_id,
            requirement_text=req_text,
            gap_type=gap_type,
            severity=severity,
            description=description,
            affected_systems=affected_systems,
            root_cause=root_cause,
            risk_rating=risk_rating,
            risk_score=risk_score,
            business_impact="Compliance risk and potential data exposure",
            remediation=remediation,
            remediation_complexity=complexity,
            estimated_effort="TBD",
            owner="TBD",
            target_date="TBD",
            compensating_controls=None,
            cc_effectiveness=None,
            status="Open"
        )
        self.gaps.append(gap)

    def get_summary(self) -> Dict[str, Any]:
        """Return gap analysis summary."""
        if not self.gaps:
            return {"total_gaps": 0}

        severities = [g.severity for g in self.gaps]
        types = [g.gap_type for g in self.gaps]

        return {
            "total_gaps": len(self.gaps),
            "critical": severities.count("Critical"),
            "high": severities.count("High"),
            "medium": severities.count("Medium"),
            "low": severities.count("Low"),
            "informational": severities.count("Informational"),
            "missing_controls": types.count("Missing Control"),
            "control_deficiencies": types.count("Control Deficiency"),
            "evidence_gaps": types.count("Evidence Gap"),
            "scope_gaps": types.count("Scope Gap"),
            "process_gaps": types.count("Process Gap"),
            "average_risk_score": round(
                sum(g.risk_score for g in self.gaps) / len(self.gaps), 2
            )
        }

    def export(self, output_path: str, format: str = "json"):
        """Export gap analysis results."""
        data = [asdict(g) for g in self.gaps]

        if format == "json":
            with open(output_path, 'w') as f:
                json.dump(data, f, indent=2)
        elif format == "csv":
            import csv
            if data:
                with open(output_path, 'w', newline='') as f:
                    writer = csv.DictWriter(f, fieldnames=data[0].keys())
                    writer.writeheader()
                    writer.writerows(data)


if __name__ == "__main__":
    # Example usage
    engine = GapAnalysisEngine()

    sample_controls = [
        {
            "control_id": "AC-001",
            "control_name": "Firewall Management",
            "addresses_requirements": ["1.2.1"],
            "affected_systems": ["CDE-APP-01"],
            "coverage_percentage": 100
        },
        {
            "control_id": "AC-002",
            "control_name": "MFA",
            "addresses_requirements": ["8.3.6"],
            "affected_systems": ["CDE-APP-01"],
            "coverage_percentage": 40
        }
    ]

    sample_requirements = [
        {"requirement_id": "1.2.1", "requirement_text": "Restrict inbound traffic"},
        {"requirement_id": "8.3.6", "requirement_text": "MFA for admin access"},
        {"requirement_id": "10.2.1", "requirement_text": "User ID in logs"}
    ]

    sample_evidence = [
        {"evidence_id": "EVI-001", "control_requirement": "1.2.1", "strength": "Strong"},
        {"evidence_id": "EVI-002", "control_requirement": "8.3.6", "strength": "Weak"}
    ]

    gaps = engine.analyze(sample_controls, sample_requirements, sample_evidence)

    print("=== Gap Analysis Results ===")
    for gap in gaps:
        print(f"{gap.gap_id}: {gap.requirement_id} - {gap.gap_type} ({gap.severity})")

    print("\n=== Summary ===")
    print(json.dumps(engine.get_summary(), indent=2))
