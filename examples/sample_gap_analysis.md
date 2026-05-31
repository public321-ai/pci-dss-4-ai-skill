# Sample Gap Analysis Report

## Entity Information
- **Entity Name:** Example Merchant Corp
- **Assessment Type:** Annual ROC
- **Assessment Period:** January 1, 2026 – May 31, 2026
- **Assessment Date:** June 15, 2026
- **QSA:** [Redacted]

## Executive Summary
This gap analysis identified 12 control gaps across the PCI DSS 4.0 requirement domains. Of these, 2 are rated Critical, 4 are High, 5 are Medium, and 1 is Low. The most significant gaps are in the Access Control and Vulnerability Management domains.

## Gap Summary by Domain

| Domain | Total | Critical | High | Medium | Low |
|--------|-------|----------|------|--------|-----|
| Network Security | 2 | 0 | 1 | 1 | 0 |
| Data Protection | 1 | 0 | 0 | 1 | 0 |
| Vulnerability Management | 3 | 1 | 1 | 1 | 0 |
| Access Control | 4 | 1 | 2 | 1 | 0 |
| Monitoring | 1 | 0 | 0 | 1 | 0 |
| Security Policy | 1 | 0 | 0 | 0 | 1 |

## Detailed Findings

### GAP-2026-001 — Critical
**Requirement:** 8.3.6 — Multi-factor authentication is implemented for all non-console administrative access into the CDE.

**Gap Type:** Missing Control

**Description:**
Multi-factor authentication is not implemented for administrative access to CDE servers via Remote Desktop Protocol (RDP). Administrative users can access CDE application and database servers using only username and password authentication.

**Affected Systems:**
- CDE-APP-01 (Production Web Server)
- CDE-APP-02 (Production API Server)
- CDE-DB-01 (Production Database Server)
- Jump-Host-01 (Management Jump Host)

**Root Cause:**
The organization has not prioritized MFA implementation for internal administrative access, relying on network segmentation and source IP restrictions as compensating controls.

**Risk Analysis:**
- Likelihood: 4 (Likely — brute force and credential stuffing attacks are common)
- Impact: 4 (Major — compromise of admin credentials provides full CDE access)
- Control Deficiency: 5 (Not Implemented)
- **Risk Score: 80 (High)**

**Business Impact:**
Compromised administrative credentials could allow an attacker to access, modify, or exfiltrate cardholder data without detection. This represents a direct path to data breach.

**Remediation:**
1. Evaluate MFA solutions compatible with RDP (e.g., Azure AD, Duo, Okta)
2. Configure RDP gateway to require MFA
3. Test MFA implementation in non-production environment
4. Deploy to production CDE servers
5. Document MFA procedures

**Remediation Complexity:** Medium
**Estimated Effort:** 4-6 weeks
**Owner:** IT Security Manager
**Target Date:** July 31, 2026

**Compensating Controls:**
- RDP access restricted to management VLAN
- Source IP whitelisting enforced
- Administrative accounts require 16-character complex passwords

**CC Effectiveness:** Partial — reduces attack surface but does not eliminate single-factor authentication risk.

---

### GAP-2026-002 — Critical
**Requirement:** 6.3.1 — Critical security patches are installed within one month of release.

**Gap Type:** Control Deficiency

**Description:**
Critical security patches for CDE operating systems are not consistently applied within the required one-month timeframe. Analysis of patch history shows 3 critical patches applied 45-60 days after release during the assessment period.

**Affected Systems:**
- CDE-APP-01 (RHEL 8.9 — 2 critical patches delayed)
- CDE-DB-01 (RHEL 8.9 — 1 critical patch delayed)

**Root Cause:**
Patch management process lacks automated deployment to production CDE systems. Manual change approval process creates delays, and maintenance windows are limited to monthly cycles.

**Risk Analysis:**
- Likelihood: 4 (Likely — known vulnerabilities are actively exploited)
- Impact: 5 (Critical — unpatched CDE systems are high-value targets)
- Control Deficiency: 4 (Major Gap)
- **Risk Score: 80 (High)**

**Remediation:**
1. Implement automated patch deployment for CDE systems
2. Establish emergency patch process for critical vulnerabilities
3. Increase maintenance window frequency to bi-weekly
4. Implement patch testing in staging environment
5. Document patch SLAs and escalation procedures

**Remediation Complexity:** High
**Estimated Effort:** 8-10 weeks
**Owner:** Infrastructure Manager
**Target Date:** August 15, 2026

---

### GAP-2026-003 — High
**Requirement:** 1.2.1 — Network security controls (NSCs) restrict inbound traffic to the CDE.

**Gap Type:** Control Deficiency

**Description:**
Firewall rules allow inbound HTTPS traffic from the corporate network to CDE application servers on ports 443 and 8443. While HTTPS is required for application access, the rules do not restrict source IPs to specific jump hosts or management workstations.

**Affected Systems:**
- CDE-APP-01
- CDE-APP-02

**Root Cause:**
Firewall rules were configured for operational convenience during initial deployment and were never refined to enforce least-privilege access.

**Risk Score:** 60 (Medium-High)

**Remediation:**
Restrict inbound HTTPS to CDE application servers to specific source IP ranges (jump hosts and approved management workstations).

**Target Date:** July 15, 2026

---

### GAP-2026-004 — High
**Requirement:** 10.4.1 — Audit logs are reviewed to identify anomalies or suspicious activity.

**Gap Type:** Process Gap

**Description:**
SIEM alerts are configured but review procedures are not consistently followed. Log review documentation shows gaps of 5-7 days between reviews during the assessment period.

**Risk Score:** 48 (Medium)

**Remediation:**
1. Implement daily automated SIEM alert review
2. Assign dedicated SOC analyst for PCI-related alerts
3. Document review procedures with sign-off requirements
4. Implement escalation for unreviewed alerts

**Target Date:** July 31, 2026

---

### GAP-2026-005 — Medium
**Requirement:** 12.8.2 — TPSP agreements include acknowledgment of responsibilities.

**Gap Type:** Evidence Gap

**Description:**
Third-party service provider agreements for cloud hosting provider do not include explicit PCI DSS responsibility acknowledgment. The existing MSA references security obligations but does not specifically address PCI DSS requirements.

**Risk Score:** 30 (Low-Medium)

**Remediation:**
Amend TPSP agreement or execute addendum specifically addressing PCI DSS responsibilities and AOC requirements.

**Target Date:** August 31, 2026

## Root Cause Analysis Summary

| Root Cause Category | Count | Percentage |
|---------------------|-------|------------|
| Technical Implementation Missing | 4 | 33% |
| Process Not Followed | 3 | 25% |
| Resource Constraints | 2 | 17% |
| Policy/Procedure Gap | 2 | 17% |
| Third-Party Dependency | 1 | 8% |

## Remediation Timeline

| Quarter | Critical | High | Medium | Low |
|---------|----------|------|--------|-----|
| Q3 2026 | 2 | 2 | 2 | 0 |
| Q4 2026 | 0 | 2 | 3 | 1 |

## Recommendations
1. Prioritize MFA implementation for CDE administrative access (GAP-2026-001)
2. Implement automated patch management for CDE systems (GAP-2026-002)
3. Conduct firewall rule review and hardening (GAP-2026-003)
4. Establish dedicated PCI log review process (GAP-2026-004)
5. Review and update all TPSP agreements (GAP-2026-005)
