# PCI DSS 4.0 Assessment Workflow

## Overview
This workflow defines the end-to-end process for conducting a PCI DSS 4.0 compliance assessment using AI agent support.

## Participants
- **AI Agent:** Performs initial analysis, evidence review, and gap identification
- **PCI QSA:** Validates findings, makes compliance determinations, signs ROC
- **Entity POC:** Provides evidence, clarifies scope, coordinates remediation
- **Technical Team:** Implements controls, provides system access and configurations

## Phase 1: Pre-Assessment (Weeks 1-2)

### 1.1 Engagement Setup
- [ ] Confirm assessment type (ROC, SAQ, Gap Analysis)
- [ ] Define assessment period
- [ ] Establish communication channels
- [ ] Sign engagement letter and NDA
- [ ] AI Agent: Load skill configuration and prompts

### 1.2 Scope Definition
- [ ] Entity provides network diagrams
- [ ] Entity provides data flow diagrams
- [ ] Entity provides system inventory
- [ ] AI Agent: Analyze scope documentation
- [ ] AI Agent: Identify potential scope gaps
- [ ] QSA: Validate scope boundaries
- [ ] Document in-scope and out-of-scope systems

### 1.3 Requirement Applicability
- [ ] Determine SAQ type or full ROC requirements
- [ ] Identify customized approaches
- [ ] Identify best-practice requirements (post-March 2025)
- [ ] AI Agent: Generate applicability matrix
- [ ] QSA: Review and confirm applicability

## Phase 2: Evidence Collection (Weeks 3-4)

### 2.1 Evidence Request
- [ ] AI Agent: Generate evidence request list per requirement
- [ ] Entity: Collect and organize evidence
- [ ] Entity: Submit evidence via secure portal

### 2.2 Evidence Validation
- [ ] AI Agent: Validate evidence completeness
- [ ] AI Agent: Assess evidence strength
- [ ] AI Agent: Flag missing or weak evidence
- [ ] QSA: Review flagged evidence
- [ ] Entity: Provide supplemental evidence

### 2.3 Evidence Packaging
- [ ] AI Agent: Organize evidence by requirement
- [ ] AI Agent: Generate evidence index
- [ ] QSA: Review evidence pack completeness

## Phase 3: Control Assessment (Weeks 5-7)

### 3.1 Control Mapping
- [ ] AI Agent: Map controls to requirements
- [ ] AI Agent: Identify unmapped requirements
- [ ] QSA: Validate control mappings

### 3.2 Control Testing
- [ ] AI Agent: Review configurations and settings
- [ ] AI Agent: Analyze scan results and logs
- [ ] Technical Team: Provide system access for testing
- [ ] QSA: Perform independent testing

### 3.3 Gap Analysis
- [ ] AI Agent: Compare controls to requirements
- [ ] AI Agent: Identify control deficiencies
- [ ] AI Agent: Calculate risk scores
- [ ] QSA: Validate gap findings
- [ ] Entity: Acknowledge gaps

## Phase 4: Risk Assessment (Week 8)

### 4.1 Risk Identification
- [ ] AI Agent: Identify risks from gaps
- [ ] AI Agent: Assess threat scenarios
- [ ] AI Agent: Calculate risk scores

### 4.2 Risk Evaluation
- [ ] QSA: Review risk ratings
- [ ] Entity: Provide risk context
- [ ] AI Agent: Generate risk register

### 4.3 Risk Treatment
- [ ] Entity: Propose remediation plans
- [ ] AI Agent: Evaluate remediation feasibility
- [ ] QSA: Approve risk treatment plans

## Phase 5: Reporting (Weeks 9-10)

### 5.1 Draft Report
- [ ] AI Agent: Generate draft ROC/assessment report
- [ ] AI Agent: Populate requirement statuses
- [ ] AI Agent: Document findings

### 5.2 Report Review
- [ ] QSA: Review draft report
- [ ] Entity: Review findings for accuracy
- [ ] Entity: Provide factual accuracy feedback

### 5.3 Final Report
- [ ] QSA: Finalize report
- [ ] QSA: Sign ROC (if applicable)
- [ ] AI Agent: Generate remediation tracking file

## Phase 6: Remediation Tracking (Ongoing)

### 6.1 Remediation Planning
- [ ] Entity: Create remediation action items
- [ ] AI Agent: Track remediation status
- [ ] QSA: Validate remediation plans

### 6.2 Remediation Validation
- [ ] Entity: Implement corrective actions
- [ ] Entity: Provide remediation evidence
- [ ] AI Agent: Validate remediation evidence
- [ ] QSA: Validate closure

### 6.3 Follow-up Assessment
- [ ] Schedule follow-up assessment
- [ ] AI Agent: Re-assess closed findings
- [ ] QSA: Sign off on remediation

## Decision Gates

| Gate | Criteria | Decision |
|------|----------|----------|
| Scope Validation | Scope clearly defined and documented | Proceed to Evidence Collection |
| Evidence Sufficiency | >80% strong evidence | Proceed to Control Assessment |
| Gap Severity | No Critical gaps | Proceed to Reporting |
| Risk Acceptance | All High+ risks have treatment plans | Proceed to Remediation |

## Escalation Triggers
- Scope changes during assessment
- Discovery of unauthorized CHD storage
- Critical vulnerabilities unpatched >30 days
- Missing MFA for CDE access
- Segmentation controls ineffective
- Third-party AOC expired or missing

## AI Agent Automation Points
1. **Scope Analysis:** Parse network diagrams and inventories
2. **Evidence Validation:** Batch-validate evidence strength and completeness
3. **Control Mapping:** Auto-map controls to requirements
4. **Gap Detection:** Identify missing controls and deficiencies
5. **Risk Calculation:** Calculate risk scores using formula
6. **Report Generation:** Populate ROC template fields
7. **Remediation Tracking:** Monitor action item status
