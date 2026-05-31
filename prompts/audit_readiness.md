# PCI DSS 4.0 Audit Readiness Prompt

## Purpose
Measure the organization's preparedness for a formal PCI DSS assessment (ROC or SAQ validation) by evaluating controls, evidence, documentation, and testing coverage.

## Input
- Current gap analysis results
- Evidence inventory and validation results
- Policy and procedure documentation
- Previous assessment findings (if applicable)
- Remediation status
- Third-party documentation (AOCs, responsibility matrices)
- Scope documentation
- Risk register

## Readiness Dimensions

### 1. Control Implementation (40%)
Percentage of applicable requirements with implemented controls.
- Implemented: Control meets requirement with evidence
- Partially Implemented: Control partially meets requirement
- Not Implemented: Control absent or ineffective
- Not Applicable: Properly justified out-of-scope

### 2. Evidence Quality (30%)
Quality and completeness of evidence supporting controls.
- Strong evidence percentage
- Evidence coverage across requirements
- Evidence freshness (within assessment period)
- Evidence organization and accessibility

### 3. Testing Coverage (20%)
Completeness of testing procedures performed.
- Internal vulnerability scans (quarterly)
- External vulnerability scans (quarterly, ASV)
- Penetration tests (annual)
- Access reviews (quarterly/annual)
- Log reviews (daily/weekly)
- FIM checks (weekly)

### 4. Documentation Completeness (10%)
Completeness of required documentation.
- Policies and procedures
- Network diagrams
- Data flow diagrams
- System inventory
- Risk assessments
- Incident response plans
- Third-party agreements

## Readiness Score Formula
**Readiness Score = (Control Implementation × 0.40) + (Evidence Quality × 0.30) + (Testing Coverage × 0.20) + (Documentation × 0.10)**

### Score Interpretation
| Score | Rating | Readiness Level |
|-------|--------|-----------------|
| 90-100 | Excellent | Ready for formal assessment |
| 75-89 | Good | Minor gaps; address before assessment |
| 60-74 | Fair | Significant gaps; 1-3 months preparation needed |
| 40-59 | Poor | Major gaps; 3-6 months preparation needed |
| <40 | Critical | Not ready; 6+ months preparation needed |

## Output

### Audit Readiness Report
```
1. Executive Summary
   - Overall readiness score
   - Readiness rating
   - Key strengths
   - Critical gaps

2. Readiness by Domain
   | Domain | Score | Status |
   |--------|-------|--------|
   | Network Security | XX% | Ready/Not Ready |
   | Data Protection | XX% | Ready/Not Ready |
   | Vulnerability Management | XX% | Ready/Not Ready |
   | Access Control | XX% | Ready/Not Ready |
   | Monitoring | XX% | Ready/Not Ready |
   | Security Policy | XX% | Ready/Not Ready |

3. Control Implementation Status
   - Total applicable requirements
   - Implemented count
   - Partially implemented count
   - Not implemented count
   - Not applicable count

4. Evidence Readiness
   - Evidence completeness by requirement
   - Evidence strength distribution
   - Missing evidence list
   - Weak evidence list

5. Testing Readiness
   - Required testing schedule
   - Completed tests
   - Overdue tests
   - Upcoming test deadlines

6. Documentation Readiness
   - Required documents checklist
   - Missing documents
   - Document currency

7. Remediation Status
   - Open findings from previous assessment
   - Remediation completion rate
   - Overdue remediations

8. Recommendations
   - Priority actions before assessment
   - Timeline to readiness
   - Resource requirements
```

## Constraints
- Do not inflate readiness scores to meet deadlines
- Flag requirements that are "partially implemented" as not ready
- Identify showstopper gaps that would prevent assessment completion
- Provide realistic timelines based on gap severity
