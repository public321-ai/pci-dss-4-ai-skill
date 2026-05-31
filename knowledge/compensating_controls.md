# Compensating Controls Knowledge Base

## Compensating Control Requirements (PCI DSS v4.0)

A compensating control must:
1. **Meet the original requirement's objective** — Provide the same level of protection
2. **Provide a comparable level of defense** — Not weaker than the original control
3. **Be "above and beyond" other PCI DSS requirements** — Not simply another requirement
4. **Be commensurate with the additional risk** — Proportional to the risk introduced

## Compensating Control Documentation

### Required Elements
1. **Original Requirement** — Which requirement is not met
2. **Control Objective** — What the original requirement intended to achieve
3. **Identified Risk** — Risk introduced by not meeting the requirement
4. **Compensating Control Definition** — Detailed description of the compensating control
5. **Validation** — How the control was tested
6. **Maintenance** — How the control is maintained
7. **QSA Review** — QSA attestation that the control meets all criteria

### Compensating Control Template

```
Compensating Control ID: CC-YYYY-NNN
Original Requirement: [Req ID]
Control Objective: [Objective of original requirement]

Identified Risk:
[Risk description from not meeting requirement]

Compensating Control:
[Detailed description]

How Control Meets Objective:
[Explanation of how control meets original objective]

How Control is Above and Beyond:
[Explanation of why this is not simply another requirement]

Validation:
[Testing performed]

Maintenance:
[How control is maintained and monitored]

QSA Assessment:
[ ] Control meets objective
[ ] Control provides comparable defense
[ ] Control is above and beyond
[ ] Control is commensurate with risk

QSA Signature: __________ Date: __________
```

## Common Compensating Control Scenarios

### Scenario 1: Legacy System Cannot Support MFA
**Original Requirement:** 8.3.6 (MFA for non-console admin access)
**Compensating Control:**
- Admin access restricted to physically secure jump host
- Jump host requires MFA
- Admin sessions on legacy system limited to 30 minutes
- All admin activity on legacy system recorded and reviewed daily
- Legacy system isolated in separate VLAN with no internet access

### Scenario 2: Small Merchant Cannot Afford ASV Scans Quarterly
**Original Requirement:** 11.3.2 (Quarterly external ASV scans)
**Compensating Control:**
- Monthly internal vulnerability scans performed
- Firewall rules restrict all inbound traffic except required ports
- WAF deployed and monitored
- Annual penetration testing performed
- Vulnerability alerts from vendor monitored continuously

### Scenario 3: Shared Service Account Required for Application
**Original Requirement:** 8.2.1 (Unique user ID for each user)
**Compensating Control:**
- Shared account password stored in enterprise PAM vault
- All shared account usage logged with user attribution
- Shared account access requires manager approval
- Shared account usage reviewed weekly
- Shared account password rotated daily

## QSA Evaluation Criteria

| Criterion | Assessment |
|-----------|------------|
| Meets Objective | Does the control achieve the same security outcome? |
| Comparable Defense | Is the control at least as strong as the original? |
| Above and Beyond | Is this control distinct from other PCI DSS requirements? |
| Commensurate Risk | Is the control proportional to the additional risk? |

## Red Flags for Compensating Controls
- Control is simply another PCI DSS requirement
- Control is weaker than the original requirement
- No documentation of risk analysis
- No ongoing monitoring or maintenance
- Control has not been tested
- QSA has not independently validated
