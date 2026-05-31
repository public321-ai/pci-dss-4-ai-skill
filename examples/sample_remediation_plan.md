# Sample Remediation Plan

## Plan Information
- **Plan ID:** REM-PLAN-2026-001
- **Entity:** Example Merchant Corp
- **Assessment:** PCI DSS 4.0 Annual Assessment
- **Plan Date:** June 15, 2026
- **Plan Owner:** CISO

## Executive Summary
This remediation plan addresses 6 findings from the PCI DSS 4.0 assessment. The plan prioritizes High and Medium findings with target completion dates ranging from July 15, 2026 to September 30, 2026.

## Remediation Actions

### Action 1: Implement MFA for RDP Administrative Access
- **Remediation ID:** REM-2026-001
- **Linked Finding:** FIND-2026-001
- **Linked Requirement:** 8.3.6
- **Priority:** High
- **Status:** Open
- **Owner:** IT Security Manager
- **Assigned Date:** June 15, 2026
- **Target Date:** July 31, 2026

**Description:**
Implement multi-factor authentication for all non-console administrative access to CDE servers via RDP.

**Steps:**
1. Evaluate RDP gateway MFA options (Azure AD, Duo, Okta)
2. Configure MFA integration in non-production environment
3. Test MFA with administrative user group
4. Deploy to production CDE servers
5. Update administrative access procedures
6. Train administrators on new process

**Resources Required:**
- 1 FTE Security Engineer (2 weeks)
- 0.5 FTE Network Engineer (1 week)
- MFA licenses for 15 admin users

**Validation Method:**
- Review RDP gateway configuration
- Test MFA enforcement
- Verify no bypass paths exist

**Validation Evidence:**
- RDP gateway configuration export
- MFA test results
- Updated access policy

---

### Action 2: Implement Automated Patch Management
- **Remediation ID:** REM-2026-002
- **Linked Finding:** FIND-2026-002
- **Linked Requirement:** 6.3.1
- **Priority:** High
- **Status:** Open
- **Owner:** Infrastructure Manager
- **Assigned Date:** June 15, 2026
- **Target Date:** August 15, 2026

**Description:**
Implement automated patch management for CDE systems to ensure critical patches are applied within one month.

**Steps:**
1. Procure and deploy Red Hat Satellite
2. Configure patch channels for CDE systems
3. Establish staging environment for patch testing
4. Define patch deployment windows (bi-weekly)
5. Create emergency patch process
6. Train operations team
7. Document patch SLAs

**Resources Required:**
- Red Hat Satellite licensing
- 1 FTE Linux Engineer (4 weeks)
- 0.5 FTE Security Analyst (2 weeks)

**Validation Method:**
- Review patch deployment logs
- Verify patch application within SLA
- Test emergency patch process

---

### Action 3: Refine Firewall Rules
- **Remediation ID:** REM-2026-003
- **Linked Finding:** FIND-2026-003
- **Linked Requirement:** 1.2.1
- **Priority:** Medium
- **Status:** Open
- **Owner:** Network Team Lead
- **Target Date:** July 15, 2026

**Description:**
Update firewall rules to restrict inbound HTTPS access to CDE application servers from specific source IP addresses.

**Steps:**
1. Identify approved source IP addresses
2. Update firewall rules
3. Test connectivity from approved sources
4. Verify blocked access from non-approved sources
5. Document rule changes

**Resources Required:**
- 0.5 FTE Network Engineer (1 week)

---

### Action 4: Implement Daily SIEM Review
- **Remediation ID:** REM-2026-004
- **Linked Finding:** FIND-2026-004
- **Linked Requirement:** 10.4.1
- **Priority:** Medium
- **Status:** Open
- **Owner:** SOC Manager
- **Target Date:** July 31, 2026

**Description:**
Establish daily SIEM alert review process with documented sign-off.

**Steps:**
1. Assign dedicated SOC analyst for PCI alerts
2. Create daily review checklist
3. Implement automated escalation for missed reviews
4. Configure alert prioritization
5. Document review procedures
6. Train SOC team

**Resources Required:**
- 0.25 FTE SOC Analyst (ongoing)

---

### Action 5: Update TPSP Agreement
- **Remediation ID:** REM-2026-005
- **Linked Finding:** FIND-2026-005
- **Linked Requirement:** 12.8.2
- **Priority:** Medium
- **Status:** Open
- **Owner:** Vendor Management
- **Target Date:** August 31, 2026

**Description:**
Amend cloud hosting provider agreement to include PCI DSS responsibility acknowledgment.

**Steps:**
1. Draft addendum language
2. Legal review
3. Submit to cloud provider
4. Negotiate terms
5. Execute addendum
6. Update responsibility matrix

**Resources Required:**
- Legal counsel (10 hours)
- 0.25 FTE Vendor Manager (4 weeks)

---

### Action 6: Update Information Security Policy
- **Remediation ID:** REM-2026-006
- **Linked Finding:** FIND-2026-006
- **Linked Requirement:** 12.1
- **Priority:** Low
- **Status:** Open
- **Owner:** CISO
- **Target Date:** September 30, 2026

**Description:**
Update information security policy to reflect PCI DSS 4.0 requirements.

**Steps:**
1. Review PCI DSS 4.0 policy requirements
2. Draft policy updates
3. Management review and approval
4. Distribute updated policy
5. Acknowledgment collection

**Resources Required:**
- 0.25 FTE Security Analyst (2 weeks)

## Remediation Timeline

```
Jul 2026    Aug 2026    Sep 2026
|----------|----------|----------|
REM-003    REM-002    REM-006
REM-001    REM-005
target     target     target
REM-004    
target
```

## Resource Requirements

| Resource | Hours | Cost Estimate |
|----------|-------|---------------|
| Security Engineer | 160 | $12,000 |
| Network Engineer | 80 | $6,000 |
| Linux Engineer | 160 | $12,000 |
| SOC Analyst (ongoing) | 520/year | $26,000 |
| Vendor Manager | 80 | $6,000 |
| Legal Counsel | 10 | $3,000 |
| Security Analyst | 80 | $6,000 |
| Software/Licensing | — | $15,000 |
| **Total** | | **$86,000** |

## Risk of Delay

| Action | Delay Impact | Mitigation |
|--------|-------------|------------|
| REM-001 | High — direct CHD exposure risk | Escalate to executive leadership |
| REM-002 | High — ongoing vulnerability exposure | Implement interim manual process |
| REM-003 | Medium — expanded attack surface | Temporary monitoring enhancement |
| REM-004 | Medium — delayed threat detection | Weekly review interim measure |
| REM-005 | Low — compliance documentation gap | Draft acknowledgment letter |
| REM-006 | Low — policy currency | Interim memo to staff |

## Validation Schedule

| Action | Validation Date | Validator |
|--------|----------------|-----------|
| REM-001 | August 7, 2026 | QSA |
| REM-002 | September 1, 2026 | QSA |
| REM-003 | July 22, 2026 | QSA |
| REM-004 | August 14, 2026 | QSA |
| REM-005 | September 15, 2026 | QSA |
| REM-006 | October 15, 2026 | QSA |

## Approval

**Prepared By:** CISO
**Date:** June 15, 2026

**Approved By:** CIO
**Date:** June 16, 2026

**QSA Review:** Approved
**Date:** June 17, 2026
