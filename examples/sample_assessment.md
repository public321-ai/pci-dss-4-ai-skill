# Sample PCI DSS 4.0 Assessment Report

## Entity Information
- **Entity Name:** Example Payment Solutions LLC
- **Entity Type:** Service Provider — Level 1
- **Assessment Type:** Annual Report on Compliance (ROC)
- **ROC Version:** PCI DSS v4.0
- **Assessment Period:** January 1, 2026 – December 31, 2026
- **QSA Name:** [Redacted]
- **QSA Company:** [Redacted]
- **Assessment Date:** January 15, 2027

## Executive Summary

### Scope
Example Payment Solutions LLC operates a payment processing platform that stores, processes, and transmits cardholder data on behalf of merchants. The Cardholder Data Environment (CDE) consists of:
- 12 production application servers
- 4 production database servers
- 2 payment gateway APIs
- 1 SFTP server for batch processing
- Network infrastructure (firewalls, switches, load balancers)

### Overall Compliance Status
**Compliant with Compensating Controls**

The entity meets PCI DSS 4.0 requirements with the exception of 3 findings that are being remediated. Two compensating controls have been documented and validated.

### Requirement Summary

| Domain | Implemented | Partial | Not Implemented | N/A | Compensating |
|--------|-------------|---------|-----------------|-----|--------------|
| 1. Build Secure Network | 5 | 0 | 0 | 0 | 0 |
| 2. Secure Configurations | 2 | 0 | 0 | 0 | 0 |
| 3. Protect Stored Data | 7 | 0 | 0 | 0 | 0 |
| 4. Protect Data in Transit | 2 | 0 | 0 | 0 | 0 |
| 5. Malware Protection | 4 | 0 | 0 | 0 | 0 |
| 6. Secure Development | 5 | 1 | 0 | 0 | 0 |
| 7. Access Restriction | 2 | 0 | 0 | 0 | 0 |
| 8. User Authentication | 6 | 1 | 0 | 0 | 0 |
| 9. Physical Access | 1 | 0 | 0 | 0 | 0 |
| 10. Logging/Monitoring | 7 | 0 | 0 | 0 | 0 |
| 11. Security Testing | 6 | 0 | 0 | 0 | 0 |
| 12. InfoSec Policy | 11 | 0 | 0 | 0 | 0 |

### Findings Summary
- **Critical:** 0
- **High:** 1
- **Medium:** 2
- **Low:** 0
- **Informational:** 3

## Detailed Requirement Assessment

### Requirement 1: Build and Maintain a Secure Network

#### 1.2.1 — Network security controls (NSCs) restrict inbound traffic to the CDE.
**Status:** Implemented

**Evidence:**
- EVI-001: Firewall rule export (Palo Alto NGFW) — May 15, 2026
- EVI-002: Firewall rule review documentation — May 20, 2026
- EVI-003: Network diagram showing CDE boundary — Current

**Assessment:**
Firewall rules effectively restrict inbound traffic to the CDE. Only required ports (443, 8443) are open from the DMZ to application servers. Default deny policy is enforced. Rules reviewed semi-annually per policy.

**Risk Rating:** N/A

---

### Requirement 8: Identify Users and Authenticate Access

#### 8.3.6 — Multi-factor authentication is implemented for all non-console administrative access into the CDE.
**Status:** Partially Implemented

**Evidence:**
- EVI-045: MFA configuration for VPN access — Strong
- EVI-046: RDP configuration showing no MFA — Strong
- EVI-047: Administrative access policy — Medium

**Finding:** FIND-2026-003

**Description:**
MFA is implemented for VPN-based administrative access but not for direct RDP connections from the management network to CDE servers. This creates a single-factor authentication path for administrative access.

**Risk Rating:** High (Score: 80)

**Remediation:**
Configure RDP gateway to require MFA. Target completion: February 28, 2027.

**Compensating Controls:**
- CC-001: RDP access restricted to management VLAN with source IP whitelisting
- CC-002: Administrative accounts require 16-character passwords with 90-day rotation

**QSA Notes:**
Compensating controls reduce but do not eliminate risk. MFA implementation is strongly recommended.

---

### Requirement 6: Develop and Maintain Secure Systems and Software

#### 6.4.1 — Public-facing web applications are protected against attacks.
**Status:** Implemented

**Evidence:**
- EVI-025: WAF configuration (AWS WAF) — Strong
- EVI-026: Code review documentation — Medium
- EVI-027: Penetration test report (external) — Strong

**Assessment:**
Public-facing payment APIs are protected by AWS WAF with managed rule sets. Annual penetration testing performed by qualified third party. Code reviews include security checks. Web application firewall logs reviewed weekly.

---

## Findings Detail

### FIND-2026-003 — High
**Requirement:** 8.3.6
**Title:** Missing MFA for RDP Administrative Access
**Status:** Open
**Target Date:** February 28, 2027

[See Requirement 8.3.6 assessment above]

### FIND-2026-007 — Medium
**Requirement:** 6.3.1
**Title:** Delayed Critical Patch Application
**Status:** Open
**Target Date:** March 15, 2027

**Description:**
Three critical security patches for CDE RHEL servers were applied 45-60 days after release, exceeding the one-month requirement.

**Evidence:**
- EVI-031: Patch management logs
- EVI-032: Change management records

### FIND-2026-009 — Medium
**Requirement:** 12.8.2
**Title:** TPSP Agreement Missing PCI DSS Acknowledgment
**Status:** Open
**Target Date:** March 31, 2027

**Description:**
Cloud hosting provider agreement does not explicitly include PCI DSS responsibility acknowledgment.

## Compensating Controls

### CC-001 — RDP Source IP Restriction
**Original Requirement:** 8.3.6
**Description:** RDP access to CDE servers is restricted to the management VLAN (10.10.0.0/24) and specific source IP addresses of approved administrative workstations.
**Meets Objective:** Partial
**Tested:** Yes
**QSA Validated:** Yes

### CC-002 — Enhanced Admin Password Policy
**Original Requirement:** 8.3.6
**Description:** Administrative accounts require 16-character minimum passwords with complexity requirements and 90-day rotation.
**Meets Objective:** Partial
**Tested:** Yes
**QSA Validated:** Yes

## Third-Party Service Providers

| TPSP | Service | CHD Access | AOC Current | Responsibility Matrix |
|------|---------|------------|-------------|----------------------|
| AWS | Cloud Hosting | Yes | Yes | Yes |
| Auth0 | Identity Management | No | Yes | Yes |
| Datadog | Monitoring | No | Yes | Yes |
| Stripe | Payment Processing | Yes | Yes | Yes |

## QSA Attestation

This Report on Compliance is based on the results of an assessment conducted in accordance with PCI DSS v4.0. The assessment included testing of the entity's controls as described in this report.

**QSA Signature:** _________________________
**Date:** January 15, 2027

**Entity Acknowledgment:**
I acknowledge that the information in this ROC accurately represents the results of the PCI DSS assessment.

**Entity Signature:** _________________________
**Date:** January 15, 2027
