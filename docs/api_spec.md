# PCI DSS 4.0 AI Agent Skill — API Specification

## Overview
RESTful API specification for the PCI DSS 4.0 AI Agent Skill tools and services.

**Base URL:** `/api/v1`
**Content-Type:** `application/json`
**Authentication:** Bearer token

## Endpoints

### Control Mapping

#### POST /controls/map
Map organizational controls to PCI DSS 4.0 requirements.

**Request:**
```json
{
  "controls": [
    {
      "control_id": "AC-001",
      "control_name": "Firewall Management",
      "description": "Firewalls restrict inbound traffic",
      "addresses_requirements": ["1.2.1", "1.2.2"],
      "evidence_refs": ["EVI-001"],
      "coverage_percentage": 100
    }
  ],
  "requirements": ["1.2.1", "1.2.2", "8.3.6"],
  "entity_id": "entity-001"
}
```

**Response:**
```json
{
  "mappings": [
    {
      "requirement_id": "1.2.1",
      "control_id": "AC-001",
      "mapping_type": "Direct",
      "coverage_percentage": 100,
      "status": "Mapped"
    },
    {
      "requirement_id": "8.3.6",
      "control_id": null,
      "mapping_type": "Gap",
      "coverage_percentage": 0,
      "status": "Unmapped"
    }
  ],
  "summary": {
    "total_requirements": 3,
    "mapped": 2,
    "gaps": 1,
    "coverage_percentage": 66.67
  }
}
```

### Evidence Validation

#### POST /evidence/validate
Validate audit evidence for completeness, relevance, and strength.

**Request:**
```json
{
  "evidence_items": [
    {
      "evidence_id": "EVI-001",
      "type": "Configuration",
      "description": "Firewall rule export",
      "source": "Palo Alto NGFW",
      "date": "2026-05-15",
      "linked_controls": ["1.2.1"]
    }
  ],
  "requirement": {
    "requirement_id": "1.2.1",
    "evidence_requirements": ["firewall rules", "inbound traffic"]
  }
}
```

**Response:**
```json
{
  "results": [
    {
      "evidence_id": "EVI-001",
      "status": "Accepted",
      "strength": "Strong",
      "completeness": "Complete",
      "relevance": "Direct",
      "accuracy": "Verified",
      "issues": []
    }
  ],
  "summary": {
    "total": 1,
    "accepted": 1,
    "rejected": 0,
    "supplemental_required": 0
  }
}
```

### Risk Calculation

#### POST /risk/calculate
Calculate compliance risk score using PCI DSS formula.

**Request:**
```json
{
  "risk_id": "RISK-001",
  "requirement_id": "8.3.6",
  "likelihood": 4,
  "impact": 4,
  "control_deficiency": 5,
  "threat_scenarios": ["Credential theft", "Brute force"],
  "affected_assets": ["CDE-APP-01"]
}
```

**Response:**
```json
{
  "risk_id": "RISK-001",
  "requirement_id": "8.3.6",
  "risk_score": 80,
  "risk_rating": "High",
  "likelihood": 4,
  "impact": 4,
  "control_deficiency": 5,
  "residual_risk": null,
  "residual_risk_rating": null
}
```

#### POST /risk/residual
Calculate residual risk after compensating controls.

**Request:**
```json
{
  "risk_id": "RISK-001",
  "compensating_controls_effectiveness": 0.3
}
```

**Response:**
```json
{
  "risk_id": "RISK-001",
  "original_score": 80,
  "residual_score": 48,
  "residual_rating": "Medium",
  "effectiveness": 0.3
}
```

### Gap Analysis

#### POST /gaps/analyze
Perform gap analysis comparing controls to requirements.

**Request:**
```json
{
  "controls": [],
  "requirements": [],
  "evidence": [],
  "entity_id": "entity-001"
}
```

**Response:**
```json
{
  "gaps": [
    {
      "gap_id": "GAP-2026-001",
      "requirement_id": "8.3.6",
      "gap_type": "Missing Control",
      "severity": "High",
      "risk_score": 80,
      "status": "Open"
    }
  ],
  "summary": {
    "total_gaps": 1,
    "critical": 0,
    "high": 1,
    "medium": 0,
    "average_risk_score": 80
  }
}
```

### Audit Readiness

#### POST /readiness/calculate
Calculate audit readiness score.

**Request:**
```json
{
  "controls": [],
  "evidence": [],
  "testing_coverage": {
    "required_tests": ["Q1-ASV", "Q2-ASV", "Annual-PenTest"],
    "completed_tests": ["Q1-ASV", "Q2-ASV"]
  },
  "documentation": {
    "required_documents": ["Security Policy", "Network Diagram"],
    "available_documents": ["Security Policy"]
  }
}
```

**Response:**
```json
{
  "overall_score": 72.5,
  "rating": "Fair",
  "control_implementation_score": 85,
  "evidence_quality_score": 70,
  "testing_coverage_score": 66.67,
  "documentation_score": 50,
  "recommendations": [
    "Complete overdue security testing",
    "Develop missing network diagram"
  ]
}
```

### Remediation Tracking

#### POST /remediation/create
Create remediation action.

**Request:**
```json
{
  "finding_id": "FIND-001",
  "requirement_id": "8.3.6",
  "action_description": "Implement MFA for RDP access",
  "owner": "IT Security Manager",
  "target_date": "2026-07-31",
  "priority": "High",
  "action_type": "Corrective"
}
```

**Response:**
```json
{
  "remediation_id": "REM-2026-001",
  "linked_finding": "FIND-001",
  "status": "Open",
  "progress_percentage": 0,
  "target_date": "2026-07-31"
}
```

#### PATCH /remediation/{id}/progress
Update remediation progress.

**Request:**
```json
{
  "progress_percentage": 50,
  "notes": "MFA configured for VPN, RDP pending"
}
```

**Response:**
```json
{
  "remediation_id": "REM-2026-001",
  "status": "In Progress",
  "progress_percentage": 50,
  "updated_at": "2026-06-15T10:00:00Z"
}
```

#### POST /remediation/{id}/validate
Validate remediation closure.

**Request:**
```json
{
  "validator": "QSA-001",
  "validation_date": "2026-08-01",
  "validation_evidence": ["EVI-050"]
}
```

**Response:**
```json
{
  "remediation_id": "REM-2026-001",
  "status": "Validated",
  "validator": "QSA-001",
  "validation_date": "2026-08-01"
}
```

## Error Responses

### 400 Bad Request
```json
{
  "error": "INVALID_INPUT",
  "message": "Likelihood must be between 1 and 5",
  "field": "likelihood"
}
```

### 404 Not Found
```json
{
  "error": "NOT_FOUND",
  "message": "Remediation REM-2026-999 not found"
}
```

### 422 Unprocessable Entity
```json
{
  "error": "VALIDATION_ERROR",
  "message": "Evidence date outside assessment period",
  "evidence_id": "EVI-001"
}
```

## Rate Limits
- Control Mapping: 100 requests/minute
- Evidence Validation: 200 requests/minute
- Risk Calculation: 500 requests/minute
- Gap Analysis: 50 requests/minute
- Audit Readiness: 50 requests/minute
- Remediation: 100 requests/minute

## Webhooks

### Finding Created
```json
{
  "event": "finding.created",
  "finding_id": "FIND-2026-001",
  "severity": "High",
  "requirement_id": "8.3.6",
  "timestamp": "2026-06-15T10:00:00Z"
}
```

### Remediation Overdue
```json
{
  "event": "remediation.overdue",
  "remediation_id": "REM-2026-001",
  "target_date": "2026-07-31",
  "days_overdue": 5,
  "timestamp": "2026-08-05T10:00:00Z"
}
```
