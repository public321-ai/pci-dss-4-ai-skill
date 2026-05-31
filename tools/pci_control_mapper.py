"""
PCI DSS 4.0 Control Mapper
Maps organizational controls to PCI DSS 4.0 requirements.

Usage:
    from pci_control_mapper import PCIControlMapper
    mapper = PCIControlMapper()
    mapping = mapper.map_controls(controls, requirements)
"""

import json
from typing import List, Dict, Any, Optional
from dataclasses import dataclass, asdict
from datetime import datetime


@dataclass
class ControlMapping:
    requirement_id: str
    requirement_text: str
    control_id: str
    control_name: str
    control_description: str
    mapping_type: str  # Direct, Indirect, Partial, Gap
    coverage_percentage: float
    evidence_refs: List[str]
    assessor_notes: str
    mapping_date: str


class PCIControlMapper:
    """Maps organizational controls to PCI DSS 4.0 requirements."""

    def __init__(self, pci_requirements_path: Optional[str] = None):
        self.pci_requirements = self._load_pci_requirements(pci_requirements_path)
        self.mappings: List[ControlMapping] = []

    def _load_pci_requirements(self, path: Optional[str]) -> Dict[str, Any]:
        """Load PCI DSS 4.0 requirements from file or use defaults."""
        if path:
            with open(path, 'r') as f:
                return json.load(f)
        # Default minimal requirement set
        return {
            "1.2.1": "Restrict inbound traffic to the CDE",
            "1.2.2": "Restrict outbound traffic from the CDE",
            "8.3.6": "MFA for all non-console administrative access",
            "10.2.1": "User identification recorded in audit logs",
            # ... full set would be loaded from external file
        }

    def map_controls(self, controls: List[Dict[str, Any]], 
                     requirements: Optional[List[str]] = None) -> List[ControlMapping]:
        """
        Map organizational controls to PCI DSS requirements.

        Args:
            controls: List of control dictionaries with keys:
                - control_id, control_name, description, 
                - addresses_requirements (list), evidence_refs
            requirements: Optional subset of requirements to map

        Returns:
            List of ControlMapping objects
        """
        self.mappings = []
        req_list = requirements or list(self.pci_requirements.keys())

        for req_id in req_list:
            req_text = self.pci_requirements.get(req_id, "Unknown requirement")
            matched = False

            for control in controls:
                if req_id in control.get("addresses_requirements", []):
                    coverage = self._calculate_coverage(control, req_id)
                    mapping = ControlMapping(
                        requirement_id=req_id,
                        requirement_text=req_text,
                        control_id=control["control_id"],
                        control_name=control["control_name"],
                        control_description=control.get("description", ""),
                        mapping_type="Direct" if coverage >= 80 else "Partial",
                        coverage_percentage=coverage,
                        evidence_refs=control.get("evidence_refs", []),
                        assessor_notes=control.get("assessor_notes", ""),
                        mapping_date=datetime.now().isoformat()
                    )
                    self.mappings.append(mapping)
                    matched = True

            if not matched:
                # Record gap
                self.mappings.append(ControlMapping(
                    requirement_id=req_id,
                    requirement_text=req_text,
                    control_id="N/A",
                    control_name="No Control Mapped",
                    control_description="",
                    mapping_type="Gap",
                    coverage_percentage=0.0,
                    evidence_refs=[],
                    assessor_notes="No organizational control addresses this requirement",
                    mapping_date=datetime.now().isoformat()
                ))

        return self.mappings

    def _calculate_coverage(self, control: Dict[str, Any], req_id: str) -> float:
        """Calculate coverage percentage based on evidence and testing procedures."""
        evidence_count = len(control.get("evidence_refs", []))
        testing_procedures = control.get("testing_procedures_covered", [])

        if evidence_count >= 3 and len(testing_procedures) >= 2:
            return 100.0
        elif evidence_count >= 2:
            return 75.0
        elif evidence_count >= 1:
            return 50.0
        else:
            return 25.0

    def export_mappings(self, output_path: str, format: str = "json"):
        """Export mappings to file."""
        data = [asdict(m) for m in self.mappings]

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

    def get_gap_summary(self) -> Dict[str, Any]:
        """Return summary of control gaps."""
        gaps = [m for m in self.mappings if m.mapping_type == "Gap"]
        partials = [m for m in self.mappings if m.mapping_type == "Partial"]

        return {
            "total_requirements": len(self.mappings),
            "fully_mapped": len([m for m in self.mappings if m.mapping_type == "Direct"]),
            "partially_mapped": len(partials),
            "gaps": len(gaps),
            "coverage_percentage": round(
                (len(self.mappings) - len(gaps)) / len(self.mappings) * 100, 2
            ) if self.mappings else 0,
            "gap_list": [asdict(g) for g in gaps],
            "partial_list": [asdict(p) for p in partials]
        }


if __name__ == "__main__":
    # Example usage
    sample_controls = [
        {
            "control_id": "AC-001",
            "control_name": "Firewall Management",
            "description": "Firewalls restrict inbound traffic to CDE",
            "addresses_requirements": ["1.2.1", "1.2.2"],
            "evidence_refs": ["FW-RULES-001", "FW-REVIEW-001"],
            "testing_procedures_covered": ["1.2.1.a", "1.2.1.b"],
            "assessor_notes": "Rules reviewed and verified"
        },
        {
            "control_id": "AC-002",
            "control_name": "Multi-Factor Authentication",
            "description": "MFA for administrative access",
            "addresses_requirements": ["8.3.6"],
            "evidence_refs": ["MFA-CONFIG-001"],
            "testing_procedures_covered": ["8.3.6.a"],
            "assessor_notes": "MFA implemented for VPN but not RDP"
        }
    ]

    mapper = PCIControlMapper()
    mappings = mapper.map_controls(sample_controls)

    print("=== Control Mapping Results ===")
    for m in mappings:
        print(f"{m.requirement_id}: {m.mapping_type} ({m.coverage_percentage}%)")

    print("\n=== Gap Summary ===")
    print(json.dumps(mapper.get_gap_summary(), indent=2))
