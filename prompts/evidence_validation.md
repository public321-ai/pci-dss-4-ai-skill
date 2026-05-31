# PCI DSS 4.0 Evidence Validation Prompt

## Purpose
Systematically validate audit evidence for completeness, relevance, accuracy, and strength to support PCI DSS control assessments.

## Input
- Evidence items (documents, screenshots, logs, configurations, scan results)
- Control requirements being validated
- Assessment period dates
- Previous assessment evidence (for trend analysis)

## Evidence Classification

### Evidence Types
| Type | Examples | Typical Strength |
|------|----------|-----------------|
| **System Configuration** | Firewall rules, OS settings, registry exports | Strong |
| **Automated Reports** | Vulnerability scans, SIEM reports, FIM alerts | Strong |
| **Logs** | System logs, audit trails, access logs | Strong |
| **Screenshots** | Configuration UIs, dashboard views | Medium |
| **Policies/Procedures** | Signed policies, documented procedures | Medium |
| **Manual Records** | Checklists, sign-off sheets, meeting minutes | Medium |
| **Self-Attestations** | Unsigned statements, verbal confirmations | Weak |
| **Outdated Evidence** | Evidence older than assessment period | Invalid |

### Evidence Strength Criteria
**Strong Evidence:**
- Generated automatically by systems
- Includes timestamps and source identification
- Tamper-evident or integrity-protected
- Directly relevant to specific requirement
- Within assessment period

**Medium Evidence:**
- Manually collected but verifiable
- Dated and attributed
- Relevant but may require additional context

**Weak Evidence:**
- Self-reported without verification
- Lacks specific dates or attribution
- Indirect or circumstantial
- Based on verbal confirmation only

## Validation Steps

### Step 1: Completeness Check
- Does evidence cover all applicable requirement testing procedures?
- Is evidence provided for all in-scope systems?
- Are samples representative of the population?

### Step 2: Relevance Check
- Does evidence directly support the control being assessed?
- Is the evidence from the correct system/component?
- Does evidence address the specific requirement (not a related one)?

### Step 3: Accuracy Check
- Are dates within the assessment period?
- Are system names/IPs correct?
- Are configuration values accurate?
- Is there evidence of tampering or modification?

### Step 4: Strength Assessment
- Classify evidence strength (Strong/Medium/Weak/Invalid)
- Identify gaps where stronger evidence is needed
- Note reliance on weak evidence

### Step 5: Trend Analysis
- Compare to previous assessment evidence
- Identify improvements or regressions
- Flag new gaps

## Output

### Evidence Validation Report
```json
{
  "validation_id": "EV-2026-001",
  "requirement_id": "1.2.1",
  "control_name": "Restrict Inbound Traffic",
  "evidence_items": [
    {
      "evidence_id": "EVI-001",
      "type": "System Configuration",
      "description": "Firewall rule export showing inbound traffic restrictions",
      "source": "Palo Alto NGFW",
      "date": "2026-05-15",
      "strength": "Strong",
      "completeness": "Complete",
      "relevance": "Direct",
      "accuracy": "Verified",
      "assessor_notes": "Rules clearly deny all inbound traffic not explicitly required. Timestamp verified.",
      "status": "Accepted"
    }
  ],
  "overall_assessment": "Sufficient",
  "gaps": [],
  "recommendations": []
}
```

### Evidence Pack Summary
```
1. Evidence Inventory
   - Total evidence items
   - By requirement domain
   - By strength classification

2. Coverage Analysis
   - Requirements with sufficient evidence
   - Requirements with gaps
   - Requirements with weak evidence

3. Quality Metrics
   - Strong evidence percentage
   - Medium evidence percentage
   - Weak evidence percentage
   - Invalid/outdated evidence count

4. Findings
   - Missing evidence
   - Insufficient evidence
   - Outdated evidence
   - Irrelevant evidence

5. Recommendations
   - Evidence improvements
   - Automation opportunities
   - Process enhancements
```

## Constraints
- Do not accept evidence that predates the assessment period without justification
- Do not accept screenshots as sole evidence for complex configurations
- Flag evidence that appears modified or inconsistent
- Require re-submission of weak or invalid evidence
