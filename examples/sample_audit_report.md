# Sample Audit Findings Report

## Audit Information
- **Audit ID:** AUDIT-2026-001
- **Entity:** Example Merchant Corp
- **Audit Type:** PCI DSS 4.0 Annual Assessment
- **Audit Period:** January 1, 2026 – May 31, 2026
- **Report Date:** June 15, 2026

## Findings Register

### Finding 1: Missing MFA for Administrative Access
- **ID:** FIND-2026-001
- **Requirement:** 8.3.6
- **Severity:** High
- **Status:** Open
- **Owner:** IT Security Manager
- **Target Date:** July 31, 2026

**Description:**
Multi-factor authentication is not implemented for RDP-based administrative access to CDE servers. Administrative users can authenticate using only username and password.

**Evidence:**
- RDP configuration showing no MFA requirement
- Administrative access policy (version 2.1)
- Interview with IT Security Manager (June 10, 2026)

**Root Cause:**
Organization has not prioritized MFA implementation for internal administrative access paths.

**Risk:**
Compromised administrative credentials could provide unauthorized access to CDE systems, leading to potential data breach.

**Recommendation:**
Implement MFA for all non-console administrative access to CDE systems. Evaluate RDP gateway solutions with MFA integration.

**Management Response:**
We acknowledge this finding. We will implement MFA for RDP access using our existing Azure AD infrastructure. Target completion: July 31, 2026.

---

### Finding 2: Delayed Critical Patch Application
- **ID:** FIND-2026-002
- **Requirement:** 6.3.1
- **Severity:** High
- **Status:** Open
- **Owner:** Infrastructure Manager
- **Target Date:** August 15, 2026

**Description:**
Critical security patches for CDE operating systems were not applied within the required one-month timeframe during the assessment period.

**Evidence:**
- Patch management logs (January–May 2026)
- Change management records
- Vulnerability scan results showing unpatched systems

**Root Cause:**
Manual patch deployment process and limited maintenance windows cause delays.

**Recommendation:**
Implement automated patch management for CDE systems and establish emergency patch procedures.

**Management Response:**
We will implement Red Hat Satellite for automated patch management and establish bi-weekly maintenance windows. Target completion: August 15, 2026.

---

### Finding 3: Incomplete Firewall Rules
- **ID:** FIND-2026-003
- **Requirement:** 1.2.1
- **Severity:** Medium
- **Status:** Open
- **Owner:** Network Team Lead
- **Target Date:** July 15, 2026

**Description:**
Firewall rules allow inbound HTTPS from the entire corporate network rather than restricting to specific management hosts.

**Evidence:**
- Firewall rule export (May 15, 2026)
- Network diagram
- Policy review

**Recommendation:**
Refine firewall rules to restrict inbound access to specific source IP addresses.

**Management Response:**
We will update firewall rules to restrict access to approved jump hosts only. Target completion: July 15, 2026.

---

### Finding 4: Inconsistent Log Review
- **ID:** FIND-2026-004
- **Requirement:** 10.4.1
- **Severity:** Medium
- **Status:** Open
- **Owner:** SOC Manager
- **Target Date:** July 31, 2026

**Description:**
SIEM alert review documentation shows gaps of 5-7 days between reviews.

**Evidence:**
- SIEM review logs (January–May 2026)
- SOC procedure documentation
- Interview with SOC Manager

**Recommendation:**
Implement daily SIEM alert review with documented sign-off.

**Management Response:**
We will assign a dedicated analyst for daily PCI-related SIEM review and implement automated escalation for missed reviews. Target completion: July 31, 2026.

---

### Finding 5: Missing TPSP PCI Acknowledgment
- **ID:** FIND-2026-005
- **Requirement:** 12.8.2
- **Severity:** Medium
- **Status:** Open
- **Owner:** Vendor Management
- **Target Date:** August 31, 2026

**Description:**
Cloud hosting provider agreement lacks explicit PCI DSS responsibility acknowledgment.

**Evidence:**
- TPSP agreement (executed January 2025)
- Responsibility matrix (draft)

**Recommendation:**
Amend agreement or execute addendum with PCI DSS responsibility language.

**Management Response:**
We will negotiate an addendum with our cloud provider. Target completion: August 31, 2026.

---

### Finding 6: Outdated Security Policy
- **ID:** FIND-2026-006
- **Requirement:** 12.1
- **Severity:** Low
- **Status:** Open
- **Owner:** CISO
- **Target Date:** September 30, 2026

**Description:**
Information security policy was last updated in 2024 and does not reference PCI DSS 4.0 requirements.

**Evidence:**
- Information security policy (version 3.2, dated March 2024)
- Policy review records

**Recommendation:**
Update information security policy to reflect PCI DSS 4.0 requirements and current organizational structure.

**Management Response:**
We will update the policy and obtain management approval. Target completion: September 30, 2026.

## Findings Summary by Severity

| Severity | Count | Open | Closed |
|----------|-------|------|--------|
| Critical | 0 | 0 | 0 |
| High | 2 | 2 | 0 |
| Medium | 3 | 3 | 0 |
| Low | 1 | 1 | 0 |
| **Total** | **6** | **6** | **0** |

## Risk Trend
Compared to the previous assessment (2025):
- High findings decreased from 3 to 2
- Medium findings decreased from 5 to 3
- Overall risk posture improved

## Recommendations
1. Prioritize MFA implementation to address highest-risk finding
2. Accelerate patch management process improvements
3. Establish quarterly firewall rule review cadence
4. Implement automated log review monitoring
5. Complete TPSP agreement updates
