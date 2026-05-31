# PCI DSS 4.0 Risk Assessment Prompt

## Purpose
Evaluate compliance risks associated with PCI DSS control gaps and deficiencies. Calculate risk scores and prioritize remediation efforts.

## Risk Formula
**Risk Score = Likelihood × Impact × Control Deficiency**

### Likelihood (1-5)
| Score | Description |
|-------|-------------|
| 1 | Rare — Exploit requires insider access and specialized knowledge |
| 2 | Unlikely — Exploit possible but requires significant effort |
| 3 | Possible — Exploit feasible with moderate effort and tools |
| 4 | Likely — Exploit easy with publicly available tools |
| 5 | Almost Certain — Exploit trivial or already occurring |

### Impact (1-5)
| Score | Description |
|-------|-------------|
| 1 | Negligible — No CHD exposure, minimal operational impact |
| 2 | Minor — Limited CHD exposure, contained impact |
| 3 | Moderate — Significant CHD exposure, regulatory notification possible |
| 4 | Major — Massive CHD exposure, brand damage, fines likely |
| 5 | Critical — Complete CDE compromise, existential business threat |

### Control Deficiency (1-5)
| Score | Description |
|-------|-------------|
| 1 | Fully Implemented — Control meets requirement with strong evidence |
| 2 | Minor Gap — Control mostly implemented, minor weakness |
| 3 | Moderate Gap — Control partially implemented, significant weakness |
| 4 | Major Gap — Control minimally implemented, major weakness |
| 5 | Not Implemented — Control absent or completely ineffective |

### Risk Score Interpretation
| Range | Rating | Action |
|-------|--------|--------|
| 100-125 | Critical | Immediate remediation required; escalate to executive leadership |
| 75-99 | High | Urgent remediation; prioritize resources |
| 40-74 | Medium | Planned remediation; monitor closely |
| 10-39 | Low | Remediate as resources allow; accept with monitoring |
| 1-9 | Informational | Document; no immediate action required |

## Input
- Gap analysis results
- Threat intelligence (relevant to payment card industry)
- Vulnerability scan results
- Penetration test findings
- Incident history
- Control deficiency details
- Asset criticality ratings

## Output Structure

### Risk Register Entry
```json
{
  "risk_id": "RISK-2026-001",
  "requirement_id": "8.3.6",
  "control_name": "Multi-Factor Authentication for Non-Console Administrative Access",
  "risk_description": "MFA is not implemented for administrative access to CDE servers via RDP, allowing single-factor authentication that could be compromised via credential theft.",
  "likelihood": 4,
  "impact": 4,
  "control_deficiency": 5,
  "risk_score": 80,
  "risk_rating": "High",
  "threat_scenarios": [
    "Phishing attack compromising admin credentials",
    "Brute force attack against RDP endpoints",
    "Credential stuffing using leaked passwords"
  ],
  "affected_assets": ["CDE-APP-01", "CDE-DB-01", "Jump-Host-01"],
  "current_controls": ["Password policy enforced", "RDP restricted to internal network"],
  "residual_risk": 48,
  "treatment": "Implement MFA for all non-console administrative access to CDE systems",
  "treatment_type": "Corrective",
  "owner": "IT Security Manager",
  "target_date": "2026-07-15",
  "status": "Open",
  "review_date": "2026-06-30"
}
```

### Risk Assessment Report Sections
1. Executive Summary
2. Risk Assessment Methodology
3. Risk Register (all identified risks)
4. Risk Trends (vs. previous assessment)
5. Top Risks (Critical and High)
6. Risk Treatment Plans
7. Residual Risk Summary
8. Recommendations

## Special Considerations
- **Targeted Risk Analysis (Req 12.3.1):** Verify that risk analyses are performed for each requirement where frequency or approach is customized.
- **Emerging Threats:** Consider threats specific to payment card industry (skimming, formjacking, Magecart attacks).
- **Third-Party Risk:** Include risks introduced by TPSPs with CDE access.
- **Cloud Risk:** Evaluate shared responsibility model gaps.

## Constraints
- Do not downgrade risk ratings without evidence of compensating controls
- Do not accept "planned implementation" as risk mitigation without timeline
- Flag risks requiring executive attention
