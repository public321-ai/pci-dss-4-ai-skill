# Sample Evidence Pack

## Evidence Pack Information
- **Pack ID:** EPACK-2026-001
- **Entity:** Example Merchant Corp
- **Assessment Period:** January 1, 2026 – May 31, 2026
- **Generated:** June 10, 2026
- **Total Evidence Items:** 47

## Evidence Index

### Requirement 1: Build and Maintain a Secure Network

| Evidence ID | Type | Description | Source | Date | Strength |
|-------------|------|-------------|--------|------|----------|
| EVI-001 | Configuration | Palo Alto NGFW rule export | Palo Alto | 2026-05-15 | Strong |
| EVI-002 | Document | Firewall rule review sign-off | Network Team | 2026-05-20 | Medium |
| EVI-003 | Diagram | Network topology diagram | Network Team | 2026-05-01 | Medium |
| EVI-004 | Diagram | CDE data flow diagram | Architecture | 2026-05-01 | Medium |
| EVI-005 | Configuration | Router ACL configuration | Cisco IOS | 2026-05-15 | Strong |

### Requirement 2: Apply Secure Configurations

| Evidence ID | Type | Description | Source | Date | Strength |
|-------------|------|-------------|--------|------|----------|
| EVI-010 | Configuration | RHEL 8 STIG compliance scan | OpenSCAP | 2026-05-10 | Strong |
| EVI-011 | Document | Hardening standard v2.3 | Security Team | 2026-04-01 | Medium |
| EVI-012 | Configuration | Windows Server baseline GPO | Active Directory | 2026-05-10 | Strong |

### Requirement 3: Protect Stored Account Data

| Evidence ID | Type | Description | Source | Date | Strength |
|-------------|------|-------------|--------|------|----------|
| EVI-020 | Configuration | Database encryption settings | PostgreSQL | 2026-05-10 | Strong |
| EVI-021 | Document | Key management policy | Security Team | 2026-03-15 | Medium |
| EVI-022 | Certificate | HSM certificate of compliance | Thales | 2026-01-15 | Strong |
| EVI-023 | Scan | CHD discovery scan results | Ground Labs | 2026-05-05 | Strong |

### Requirement 8: Identify Users and Authenticate Access

| Evidence ID | Type | Description | Source | Date | Strength |
|-------------|------|-------------|--------|------|----------|
| EVI-045 | Configuration | Azure AD MFA configuration | Azure AD | 2026-05-12 | Strong |
| EVI-046 | Configuration | RDP configuration (no MFA) | Windows Server | 2026-05-12 | Strong |
| EVI-047 | Document | Administrative access policy | Security Team | 2026-02-01 | Medium |
| EVI-048 | Log | User access review — Q1 2026 | HR/IT | 2026-04-01 | Medium |
| EVI-049 | Log | Terminated user access removal | IT | 2026-05-01 | Medium |

### Requirement 10: Log and Monitor Access

| Evidence ID | Type | Description | Source | Date | Strength |
|-------------|------|-------------|--------|------|----------|
| EVI-060 | Configuration | SIEM correlation rules | Splunk | 2026-05-10 | Strong |
| EVI-061 | Log | Firewall audit logs (sample) | Palo Alto | 2026-05-01 | Strong |
| EVI-062 | Log | Database audit logs (sample) | PostgreSQL | 2026-05-01 | Strong |
| EVI-063 | Document | Log review procedure | SOC | 2026-03-01 | Medium |
| EVI-064 | Log | SIEM alert review records | SOC | 2026-05-01 | Medium |
| EVI-065 | Configuration | NTP configuration | Linux | 2026-05-10 | Strong |

### Requirement 11: Regularly Test Security

| Evidence ID | Type | Description | Source | Date | Strength |
|-------------|------|-------------|--------|------|----------|
| EVI-070 | Report | ASV scan — Q1 2026 | Approved Vendor | 2026-03-15 | Strong |
| EVI-071 | Report | ASV scan — Q2 2026 | Approved Vendor | 2026-06-01 | Strong |
| EVI-072 | Report | Internal vulnerability scan — Q1 | Tenable | 2026-03-20 | Strong |
| EVI-073 | Report | Internal vulnerability scan — Q2 | Tenable | 2026-06-05 | Strong |
| EVI-074 | Report | External penetration test | Third Party | 2026-04-15 | Strong |
| EVI-075 | Report | Internal penetration test | Third Party | 2026-04-15 | Strong |
| EVI-076 | Report | Segmentation test (11.4.5) | Third Party | 2026-04-20 | Strong |
| EVI-077 | Report | Wireless scan | Internal | 2026-05-01 | Medium |

### Requirement 12: Information Security Policy

| Evidence ID | Type | Description | Source | Date | Strength |
|-------------|------|-------------|--------|------|----------|
| EVI-080 | Document | Information security policy v3.2 | Security Team | 2024-03-01 | Medium |
| EVI-081 | Document | Risk assessment — 2026 | Risk Team | 2026-02-15 | Medium |
| EVI-082 | Document | Incident response plan v2.1 | Security Team | 2026-01-15 | Medium |
| EVI-083 | Document | Security awareness training records | HR | 2026-05-01 | Medium |
| EVI-084 | Document | TPSP responsibility matrix | Vendor Mgmt | 2026-04-01 | Medium |
| EVI-085 | Document | AWS AOC | AWS | 2026-01-01 | Strong |

## Evidence Quality Summary

| Strength | Count | Percentage |
|----------|-------|------------|
| Strong | 28 | 60% |
| Medium | 19 | 40% |
| Weak | 0 | 0% |
| Invalid | 0 | 0% |

## Evidence Gaps

| Requirement | Gap Description | Priority |
|-------------|-----------------|----------|
| 6.3.1 | Patch deployment logs for March 2026 | Medium |
| 12.8.2 | Updated TPSP agreement with PCI language | Medium |

## Chain of Custody

| Date | Action | Performed By |
|------|--------|--------------|
| 2026-06-01 | Evidence collection initiated | Entity POC |
| 2026-06-05 | Evidence submission complete | Entity POC |
| 2026-06-08 | Evidence intake and indexing | AI Agent |
| 2026-06-10 | Evidence validation complete | AI Agent |
| 2026-06-12 | Evidence review complete | QSA |
