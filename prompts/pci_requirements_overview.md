# PCI DSS 4.0 Requirements Overview Prompt

## Context
You are reviewing an organization's PCI DSS 4.0 control environment. Provide a structured overview of applicable requirements based on the entity's scope and processing methods.

## Input
- Entity type (merchant, service provider, sub-service provider)
- Processing volume (if merchant)
- Cardholder data environment (CDE) description
- Payment channels (e.g., e-commerce, POS, MOTO)
- Third-party service providers involved
- SAQ type or ROC applicability

## Output Structure

### 1. Scope Summary
- In-scope systems and networks
- Out-of-scope systems (with justification)
- Connected systems and segmentation approach
- Third-party dependencies

### 2. Applicable Requirements Matrix

| Requirement Domain | Requirement IDs | Applicability | Approach |
|-------------------|-----------------|---------------|----------|
| Build and Maintain a Secure Network | 1.1 - 1.5 | All | Defined |
| Protect Account Data | 3.1 - 3.7 | All | Defined |
| Maintain a Vulnerability Management Program | 6.1 - 6.5 | All | Defined/Customized |
| Implement Strong Access Control Measures | 7.1 - 8.6 | All | Defined |
| Regularly Monitor and Test Networks | 10.1 - 12.10 | All | Defined/Customized |
| Maintain an Information Security Policy | 12.1 - 12.11 | All | Defined |

### 3. Customized Approach Requirements
Identify requirements where the entity uses a customized approach (not the defined approach):
- Requirement ID
- Customized approach summary
- QSA validation status

### 4. Best Practice Requirements (Post-March 2025)
Identify requirements that transitioned from best practice to mandatory:
- Requirement ID
- Previous status (best practice)
- Current status (mandatory)
- Implementation status

### 5. Requirement Detail Template
For each applicable requirement, provide:
```
Requirement: [ID] [Title]
Description: [Full requirement text]
Testing Procedures: [Applicable testing procedures]
Defined Approach: [Standard implementation]
Customized Approach: [If applicable]
Compensating Controls: [If applicable]
Evidence Required: [List of evidence types]
Frequency: [One-time / Annual / Quarterly / Monthly / Continuous]
```

## Special Considerations
- **Requirement 11.4.5:** Segmentation validation — critical for scope reduction
- **Requirement 6.4.1:** Public-facing web application security — mandatory for e-commerce
- **Requirement 8.3.6:** MFA for all non-console administrative access
- **Requirement 12.3.1:** Targeted risk analysis for each PCI DSS requirement
- **Requirement 12.8:** Third-party service provider management

## Output Constraints
- Do not assess implementation status in this prompt (use gap_analysis.md)
- Do not make compliance determinations
- Focus on applicability and evidence requirements
