# PCI DSS 4.0 Gap Analysis Prompt

## Purpose
Compare the organization's current control environment against PCI DSS 4.0 requirements to identify missing controls, control deficiencies, and compliance gaps.

## Input
- Organizational controls inventory
- PCI DSS 4.0 requirements (applicable subset)
- Evidence inventory
- Policy and procedure documentation
- System configurations
- Previous assessment results (if available)
- Third-party control documentation

## Gap Types

### 1. Missing Control (Not Implemented)
The organization has no control addressing the requirement.
- **Severity:** High to Critical
- **Example:** No MFA implemented for administrative access (Req 8.3.6)

### 2. Control Deficiency (Partially Implemented)
A control exists but does not fully meet the requirement.
- **Severity:** Medium to High
- **Example:** MFA implemented for some admin accounts but not all CDE servers

### 3. Evidence Gap
A control may exist but cannot be verified due to missing evidence.
- **Severity:** Medium
- **Example:** Access reviews claimed but no documentation provided

### 4. Scope Gap
A requirement applies but was not assessed due to scope limitations.
- **Severity:** High
- **Example:** Cloud environment not included in scope but processes CHD

### 5. Process Gap
A control exists technically but supporting processes are inadequate.
- **Severity:** Medium
- **Example:** Vulnerability scans performed but no remediation process

## Gap Analysis Steps

### Step 1: Requirement Mapping
For each applicable requirement:
- Document the requirement text
- Identify the defined approach
- Note any customized approach
- List testing procedures

### Step 2: Control Identification
Identify organizational controls that address each requirement:
- Control name and description
- Control owner
- Implementation date
- Evidence references

### Step 3: Gap Identification
Compare controls to requirements:
- Does the control address all testing procedures?
- Is the control implemented across all in-scope systems?
- Is the control operating effectively?
- Is evidence available and sufficient?

### Step 4: Severity Assessment
Rate each gap:
- **Critical:** Direct CHD exposure risk, immediate action required
- **High:** Significant compliance risk, urgent action required
- **Medium:** Moderate risk, planned action required
- **Low:** Minor risk, action as resources allow
- **Informational:** Observation, no immediate action

### Step 5: Root Cause Analysis
For significant gaps, identify root causes:
- Policy/procedure missing
- Technical implementation missing
- Process not followed
- Resource constraints
- Knowledge gaps
- Third-party dependency

## Output

### Gap Analysis Report
```json
{
  "gap_id": "GAP-2026-001",
  "requirement_id": "8.3.6",
  "requirement_text": "Multi-factor authentication is implemented for all non-console administrative access into the CDE.",
  "gap_type": "Control Deficiency",
  "severity": "High",
  "description": "MFA is implemented for CDE servers accessed via VPN but not for direct RDP access from the management network.",
  "affected_systems": ["CDE-APP-01", "CDE-APP-02", "CDE-DB-01"],
  "root_cause": "Technical implementation incomplete — RDP gateway was not configured for MFA integration.",
  "risk_rating": "High",
  "risk_score": 80,
  "business_impact": "Administrative credentials compromised via RDP brute force could provide direct CDE access without secondary authentication.",
  "remediation": "Configure RDP gateway to require MFA via integration with existing MFA provider (e.g., Azure AD, Duo, Okta).",
  "remediation_complexity": "Medium",
  "estimated_effort": "2-4 weeks",
  "owner": "IT Security Manager",
  "target_date": "2026-07-15",
  "compensating_controls": "RDP access restricted to management VLAN and source IP whitelisting.",
  "cc_effectiveness": "Partial — reduces attack surface but does not eliminate single-factor authentication risk.",
  "status": "Open"
}
```

### Gap Summary Matrix
```
| Requirement | Gap Type | Severity | Status | Target Date |
|-------------|----------|----------|--------|-------------|
| 1.2.1 | Missing | High | Open | 2026-08-01 |
| 8.3.6 | Deficiency | High | Open | 2026-07-15 |
| 10.4.1 | Evidence | Medium | Open | 2026-06-30 |
```

### Gap Analysis Report Sections
1. Executive Summary
2. Methodology
3. Scope and Applicability
4. Gap Register (detailed findings)
5. Gap Summary by Domain
6. Risk Analysis
7. Root Cause Analysis
8. Remediation Recommendations
9. Timeline and Priorities
10. Appendices (evidence references, control mappings)

## Constraints
- Do not classify gaps as "low" without justification
- Do not ignore gaps in shared services or third-party controls
- Document all assumptions made during analysis
- Distinguish between gaps and observations
