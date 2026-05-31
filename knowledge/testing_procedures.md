# PCI DSS 4.0 Testing Procedures Knowledge Base

## Testing Approach

### Defined Approach
The standard testing procedures specified by PCI SSC for each requirement. Used when the entity implements controls in the standard manner.

### Customized Approach
Entity defines its own approach to meeting a requirement, with supporting risk analysis. QSA must validate the customized approach meets the requirement intent.

### Best Practice Requirements
Requirements marked as "Best Practice" in PCI DSS 4.0 became mandatory on March 31, 2025. These include:
- 3.4.2 (Copying of CHD restricted)
- 4.2.1 (Strong cryptography for PAN in transit)
- 5.2.3 (Anti-malware periodic scans)
- 5.2.4 (Anti-malware audit logs)
- 5.4.1 (Anti-phishing mechanisms)
- 6.2.4 (Injection attack protection)
- 8.3.6 (MFA for non-console admin access)
- 8.3.7 (MFA for remote access)
- 8.5.1 (MFA misuse prevention)
- 8.6.1 (Session timeout after 15 minutes)
- 8.6.2 (Re-authentication after timeout)
- 10.4.1 (Log reviews for all system components)
- 10.4.2 (Investigation of exceptions)
- 10.7.1 (Detection of control failures)
- 11.3.1.1 (Internal vulnerability scan after significant changes)
- 11.4.5 (Segmentation testing)
- 11.5.1 (FIM or change detection)
- 11.6.1 (Payment page change detection)
- 12.3.1 (Targeted risk analysis)
- 12.8.1 (TPSP identification)
- 12.10.1 (BAU requirements)

## Common Testing Procedures by Requirement Type

### Network Security Controls (Req 1.2)
1. Examine firewall/router configurations
2. Verify rules restrict inbound/outbound traffic
3. Verify default deny policy
4. Verify no any/any rules
5. Verify rules reviewed every 6 months

### Encryption (Req 3.5, 4.2)
1. Examine encryption implementations
2. Verify key management procedures
3. Verify encryption strength (AES-256, RSA-2048+)
4. Verify key protection (HSM or secure software)
5. Verify key rotation procedures

### MFA (Req 8.3.6, 8.3.7)
1. Examine MFA configuration
2. Test MFA enforcement for admin access
3. Test MFA enforcement for remote access
4. Verify MFA cannot be bypassed
5. Verify MFA factors are independent

### Logging (Req 10.2)
1. Examine log configurations
2. Verify all required data elements present
3. Verify log integrity protection
4. Verify centralized log storage
5. Verify log review procedures

### Vulnerability Scanning (Req 11.3)
1. Review ASV scan reports (last 4 quarters)
2. Review internal scan reports (last 4 quarters)
3. Verify scan coverage (all in-scope IPs)
4. Verify re-scans after significant changes
5. Verify vulnerabilities remediated

### Penetration Testing (Req 11.4)
1. Review penetration test reports
2. Verify tester independence and qualifications
3. Verify scope includes CDE perimeter and critical systems
4. Verify methodology (NIST, OWASP, PTES)
5. Verify re-testing after remediation
6. Verify segmentation testing (if applicable)

### TPSP Management (Req 12.8)
1. Review TPSP inventory
2. Verify AOCs are current
3. Verify responsibility matrices
4. Verify agreements include PCI DSS language
5. Verify monitoring of TPSP compliance status

## Evidence Requirements by Test

| Test Type | Required Evidence | Frequency |
|-----------|-------------------|-----------|
| Configuration Review | System exports, screenshots | Annual/Change |
| Policy Review | Signed policies, procedures | Annual |
| Log Review | Log samples, review records | Quarterly/Monthly/Daily |
| Scan Review | ASV/internal scan reports | Quarterly |
| Penetration Test | Test reports, re-test results | Annual |
| Access Review | User lists, review sign-offs | Quarterly |
| Training Review | Training records, attestations | Annual |
