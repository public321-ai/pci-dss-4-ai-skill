"""
PCI DSS 4.0 Remediation Tracker
Tracks corrective actions from identification through closure.

Usage:
    from remediation_tracker import RemediationTracker
    tracker = RemediationTracker()
    tracker.create_action(finding_id, action_description, owner, target_date)
"""

import json
from typing import Dict, Any, List, Optional
from dataclasses import dataclass, asdict, field
from datetime import datetime, date


@dataclass
class RemediationAction:
    remediation_id: str
    linked_finding: str
    linked_requirement: str
    action_description: str
    action_type: str  # Corrective, Preventive, Detective, Compensating
    priority: str
    complexity: str
    estimated_effort: str
    owner: str
    assigned_date: str
    target_date: str
    actual_completion_date: Optional[str] = None
    status: str = "Open"
    progress_percentage: int = 0
    validation_method: str = ""
    validation_evidence: List[str] = field(default_factory=list)
    validator: Optional[str] = None
    validation_date: Optional[str] = None
    notes: str = ""
    escalation_required: bool = False
    escalation_date: Optional[str] = None
    milestone_dates: List[Dict[str, Any]] = field(default_factory=list)


class RemediationTracker:
    """Tracks PCI DSS remediation actions."""

    def __init__(self):
        self.actions: List[RemediationAction] = []
        self.action_counter = 0

    def create_action(self, finding_id: str, requirement_id: str,
                      action_description: str, owner: str,
                      target_date: str,
                      priority: str = "Medium",
                      action_type: str = "Corrective",
                      complexity: str = "Medium",
                      estimated_effort: str = "TBD") -> RemediationAction:
        """
        Create a new remediation action.

        Args:
            finding_id: Linked finding ID
            requirement_id: Linked PCI DSS requirement
            action_description: Detailed corrective action
            owner: Remediation owner
            target_date: Target completion date (YYYY-MM-DD)
            priority: Critical, High, Medium, Low
            action_type: Corrective, Preventive, Detective, Compensating
            complexity: Low, Medium, High, Complex
            estimated_effort: Estimated time/resource effort

        Returns:
            RemediationAction object
        """
        self.action_counter += 1

        action = RemediationAction(
            remediation_id=f"REM-{datetime.now().strftime('%Y')}-{self.action_counter:03d}",
            linked_finding=finding_id,
            linked_requirement=requirement_id,
            action_description=action_description,
            action_type=action_type,
            priority=priority,
            complexity=complexity,
            estimated_effort=estimated_effort,
            owner=owner,
            assigned_date=datetime.now().isoformat(),
            target_date=target_date
        )

        self.actions.append(action)
        return action

    def update_progress(self, remediation_id: str, 
                       progress: int,
                       notes: str = "") -> Optional[RemediationAction]:
        """Update action progress percentage."""
        action = self._find_action(remediation_id)
        if not action:
            return None

        action.progress_percentage = min(100, max(0, progress))

        if notes:
            action.notes += f"\n[{datetime.now().isoformat()}] {notes}"

        # Auto-update status based on progress
        if action.progress_percentage == 100:
            action.status = "Implemented"
        elif action.progress_percentage > 0:
            action.status = "In Progress"

        return action

    def mark_completed(self, remediation_id: str,
                       completion_date: str,
                       validation_method: str = "",
                       validation_evidence: List[str] = None) -> Optional[RemediationAction]:
        """Mark action as completed."""
        action = self._find_action(remediation_id)
        if not action:
            return None

        action.status = "Implemented"
        action.progress_percentage = 100
        action.actual_completion_date = completion_date
        action.validation_method = validation_method
        if validation_evidence:
            action.validation_evidence = validation_evidence

        return action

    def validate_closure(self, remediation_id: str,
                        validator: str,
                        validation_date: str,
                        notes: str = "") -> Optional[RemediationAction]:
        """Validate and close a remediation action."""
        action = self._find_action(remediation_id)
        if not action:
            return None

        if action.status != "Implemented":
            raise ValueError("Cannot validate action that is not implemented")

        action.status = "Validated"
        action.validator = validator
        action.validation_date = validation_date
        if notes:
            action.notes += f"\n[VALIDATION] {notes}"

        return action

    def check_overdue(self) -> List[RemediationAction]:
        """Return list of overdue actions."""
        today = date.today()
        overdue = []

        for action in self.actions:
            if action.status in ["Open", "In Progress"]:
                try:
                    target = datetime.strptime(action.target_date, "%Y-%m-%d").date()
                    if target < today:
                        action.status = "Overdue"
                        overdue.append(action)
                except ValueError:
                    continue

        return overdue

    def escalate(self, remediation_id: str, 
                reason: str = "") -> Optional[RemediationAction]:
        """Escalate an action to management."""
        action = self._find_action(remediation_id)
        if not action:
            return None

        action.escalation_required = True
        action.escalation_date = datetime.now().isoformat()
        if reason:
            action.notes += f"\n[ESCALATED] {reason}"

        return action

    def _find_action(self, remediation_id: str) -> Optional[RemediationAction]:
        """Find action by ID."""
        return next(
            (a for a in self.actions if a.remediation_id == remediation_id),
            None
        )

    def get_summary(self) -> Dict[str, Any]:
        """Return remediation tracking summary."""
        if not self.actions:
            return {"total_actions": 0}

        statuses = [a.status for a in self.actions]
        priorities = [a.priority for a in self.actions]

        return {
            "total_actions": len(self.actions),
            "open": statuses.count("Open"),
            "in_progress": statuses.count("In Progress"),
            "implemented": statuses.count("Implemented"),
            "pending_validation": statuses.count("Pending Validation"),
            "validated": statuses.count("Validated"),
            "overdue": statuses.count("Overdue"),
            "cancelled": statuses.count("Cancelled"),
            "critical": priorities.count("Critical"),
            "high": priorities.count("High"),
            "medium": priorities.count("Medium"),
            "low": priorities.count("Low"),
            "completion_rate": round(
                statuses.count("Validated") / len(self.actions) * 100, 2
            )
        }

    def get_by_status(self, status: str) -> List[RemediationAction]:
        """Get actions filtered by status."""
        return [a for a in self.actions if a.status == status]

    def get_by_owner(self, owner: str) -> List[RemediationAction]:
        """Get actions filtered by owner."""
        return [a for a in self.actions if a.owner == owner]

    def export(self, output_path: str, format: str = "json"):
        """Export remediation tracking data."""
        data = [asdict(a) for a in self.actions]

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
    tracker = RemediationTracker()

    # Create remediation actions
    action1 = tracker.create_action(
        finding_id="FIND-001",
        requirement_id="8.3.6",
        action_description="Implement MFA for all non-console administrative access",
        owner="IT Security Manager",
        target_date="2026-07-15",
        priority="High",
        complexity="Medium"
    )
    print(f"Created: {action1.remediation_id}")

    action2 = tracker.create_action(
        finding_id="FIND-002",
        requirement_id="1.2.1",
        action_description="Update firewall rules to restrict inbound traffic",
        owner="Network Team",
        target_date="2026-06-30",
        priority="High"
    )

    # Update progress
    tracker.update_progress(action1.remediation_id, 50, "MFA configured for VPN access")

    # Mark completed
    tracker.mark_completed(
        action2.remediation_id,
        "2026-06-25",
        validation_method="Firewall rule review",
        validation_evidence=["FW-RULES-UPDATED-001"]
    )

    # Validate closure
    tracker.validate_closure(action2.remediation_id, "QSA-001", "2026-06-26")

    # Check overdue
    overdue = tracker.check_overdue()
    print(f"\nOverdue actions: {len(overdue)}")

    print("\n=== Remediation Summary ===")
    print(json.dumps(tracker.get_summary(), indent=2))
