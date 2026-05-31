# PCI DSS 4.0 Requirements Knowledge Base

## Requirement Domains

### Domain 1: Build and Maintain a Secure Network

**1.1** — Processes and mechanisms for building and maintaining a secure network are defined and understood.
- Testing procedures: Review policies/procedures, interview personnel, examine documentation

**1.2** — Network security controls (NSCs) are configured and maintained.
- 1.2.1: NSCs restrict inbound traffic to the CDE
- 1.2.2: NSCs restrict outbound traffic from the CDE
- 1.2.3: NSCs are installed between all networks and the CDE
- 1.2.4: NSCs are configured to restrict traffic
- 1.2.5: NSCs do not rely on group services (any/any rules)
- 1.2.6: NSCs deny all other traffic by default
- 1.2.7: NSCs are reviewed at least every six months

**1.3** — Network access between trusted and untrusted networks is restricted.

**1.4** — Network connections are authenticated.

**1.5** — Risks to the CDE from computing devices that connect to both untrusted networks and the CDE are mitigated (no split tunneling).

### Domain 2: Apply Secure Configurations

**2.1** — Processes and mechanisms for applying secure configurations are defined and understood.

**2.2** — System components are configured and managed securely.
- 2.2.1: Only necessary functionality is enabled
- 2.2.2: Vendor default accounts/passwords are changed
- 2.2.3: Unnecessary default accounts are removed/disabled
- 2.2.4: Unnecessary functionality is removed
- 2.2.5: Security patches are installed
- 2.2.6: System security parameters are configured
- 2.2.7: Non-console admin access is encrypted

### Domain 3: Protect Stored Account Data

**3.1** — Processes and mechanisms for protecting stored account data are defined and understood.

**3.2** — Storage of account data is kept to a minimum.
- 3.2.1: Retention policy limits data storage
- 3.2.2: Data older than retention period is deleted

**3.3** — Sensitive authentication data (SAD) is not stored after authorization.
- Full track data, CVV/CVC, PIN/PIN block must never be stored

**3.4** — Access to displays of full PAN and ability to copy CHD are restricted.
- 3.4.1: PAN display masked (showing first six/last four only)
- 3.4.2: Copying of CHD restricted

**3.5** — PAN is secured wherever stored.
- 3.5.1: PAN rendered unreadable (encryption, truncation, tokenization, hashing)

**3.6** — Cryptographic keys used to protect stored account data are secured.

**3.7** — Where cryptography is used, key management processes are fully implemented.

### Domain 4: Protect Cardholder Data in Transit

**4.1** — Processes and mechanisms for protecting CHD in transit are defined and understood.

**4.2** — PAN is protected with strong cryptography during transmission.
- TLS 1.2+ required for open/public networks
- Strong encryption for private networks

### Domain 5: Protect Against Malicious Software

**5.1** — Processes and mechanisms for protecting against malware are defined and understood.

**5.2** — Malicious software is prevented, or detected and addressed.
- 5.2.1: Anti-malware deployed on all systems commonly affected by malware
- 5.2.2: Anti-malware mechanisms kept current
- 5.2.3: Anti-malware mechanisms perform periodic scans
- 5.2.4: Anti-malware mechanisms generate audit logs

**5.3** — Anti-malware mechanisms and processes are active, maintained, and monitored.

**5.4** — Anti-phishing mechanisms protect users against phishing attacks.

### Domain 6: Develop and Maintain Secure Systems and Software

**6.1** — Processes and mechanisms for developing and maintaining secure systems are defined and understood.

**6.2** — Bespoke and custom software are developed securely.
- 6.2.1: Software development follows secure coding guidelines
- 6.2.2: Software security patches installed per 6.3
- 6.2.3: Software authentication mechanisms are secure
- 6.2.4: Software protects against injection attacks

**6.3** — Security patches are installed.
- 6.3.1: Critical patches installed within one month
- 6.3.2: All security patches installed within applicable timeframes
- 6.3.3: Software security patches installed per 6.3.2

**6.4** — Public-facing web applications are protected against attacks.
- 6.4.1: WAF, code review, or other protection in place
- 6.4.2: Protection is installed in front of public-facing web applications
- 6.4.3: Protection detects and prevents web-based attacks

**6.5** — Changes to all system components are managed securely.

### Domain 7: Restrict Access to CHD by Business Need-to-Know

**7.1** — Processes and mechanisms for restricting access are defined and understood.

**7.2** — Access to system components and data is defined and assigned.
- 7.2.1: Access control system(s) in place
- 7.2.2: Access assigned based on job classification
- 7.2.3: Access authorized by management
- 7.2.4: Access removed upon termination
- 7.2.5: Inactive accounts removed/disabled within 90 days

### Domain 8: Identify Users and Authenticate Access

**8.1** — Processes and mechanisms for identifying users and authenticating access are defined and understood.

**8.2** — User identification and related accounts are strictly managed.
- 8.2.1: Unique user ID assigned to each user
- 8.2.2: Group/shared/generic accounts managed
- 8.2.3: Passwords/phrases meet complexity requirements
- 8.2.4: Passwords changed at least every 90 days (or per targeted risk analysis)
- 8.2.5: Password history prevents reuse (last 4 passwords)
- 8.2.6: First-time passwords changed on first use
- 8.2.7: Passwords not hard-coded in scripts/files

**8.3** — Strong authentication for users and administrators is established and managed.

**8.4** — Multi-factor authentication (MFA) is implemented to secure access into the CDE.
- 8.4.1: MFA for all non-console administrative access (8.3.6)
- 8.4.2: MFA for all remote access (8.3.7)
- 8.4.3: MFA for all access to CDE (if customized approach)

**8.5** — MFA systems are configured to prevent misuse.

**8.6** — Use of application and system accounts is strictly managed.
- 8.6.1: Inactive sessions terminated after 15 minutes
- 8.6.2: Re-authentication required after timeout
- 8.6.3: Maximum repeated access attempts limited (6 attempts)
- 8.6.4: Passwords not displayed in clear text

### Domain 9: Restrict Physical Access to CHD

**9.1** — Processes and mechanisms for restricting physical access are defined and understood.
- 9.1.1: Physical access controls to CDE areas
- 9.1.2: Physical access controls identify individuals
- 9.1.3: Physical access controls restrict access
- 9.1.4: Media with CHD secured
- 9.1.5: Media with CHD destroyed when no longer needed

### Domain 10: Log and Monitor Access

**10.1** — Processes and mechanisms for logging and monitoring are defined and understood.

**10.2** — Audit logs are implemented.
- 10.2.1: User identification
- 10.2.2: Event type
- 10.2.3: Date and time
- 10.2.4: Success or failure
- 10.2.5: Event origin
- 10.2.6: Identity/name of affected data/resource
- 10.2.7: System component origin

**10.3** — Audit log content includes all required elements.

**10.4** — Audit logs are reviewed.
- 10.4.1: Log reviews performed for all system components
- 10.4.2: Exceptions and anomalies investigated

**10.5** — Audit logs are protected.
- 10.5.1: Logs readable only by authorized personnel
- 10.5.2: Logs protected from modification
- 10.5.3: Logs backed up to centralized server
- 10.5.4: FIM on log files

**10.6** — Time-synchronization mechanisms support consistent time settings.
- 10.6.1: Critical clocks synchronized
- 10.6.2: Time data protected
- 10.6.3: Time settings accessible only to authorized personnel

**10.7** — Failures in critical security control systems are detected and responded to promptly.

### Domain 11: Regularly Test Security of Systems and Networks

**11.1** — Processes and mechanisms for regularly testing security are defined and understood.

**11.2** — Wireless access points are identified and monitored.
- 11.2.1: Wireless inventory maintained
- 11.2.2: Unauthorized wireless detected quarterly

**11.3** — External and internal vulnerabilities are regularly identified, prioritized, and addressed.
- 11.3.1: Internal vulnerability scans quarterly
- 11.3.2: External vulnerability scans quarterly (ASV)
- 11.3.2.1: External scans after significant changes

**11.4** — External and internal penetration testing is regularly performed.
- 11.4.1: Internal penetration testing annually
- 11.4.2: External penetration testing annually
- 11.4.3: Penetration testing covers CDE perimeter and critical systems
- 11.4.4: Penetration testing after significant changes
- 11.4.5: Segmentation controls tested annually (if applicable)
- 11.4.6: Penetration testing methodologies cover industry-accepted approaches
- 11.4.7: Re-testing performed to verify corrections

**11.5** — Network intrusions and unexpected file changes are detected and responded to.
- 11.5.1: FIM or change-detection mechanism deployed
- 11.5.2: FIM alerts investigated

**11.6** — Unauthorized changes on payment pages are detected and responded to.

### Domain 12: Support Information Security with Organizational Policies and Programs

**12.1** — A comprehensive information security policy is established, maintained, and disseminated.

**12.2** — Acceptable use policies for end-user technologies are established.

**12.3** — Risks to the CDE are identified and managed.
- 12.3.1: Targeted risk analysis performed for each PCI DSS requirement
- 12.3.2: Risk assessment performed annually
- 12.3.3: Risk assessment updated when environment changes

**12.4** — PCI DSS compliance is managed.
- 12.4.1: PCI DSS compliance program established
- 12.4.2: Roles and responsibilities defined

**12.5** — PCI DSS scope is documented and validated.
- 12.5.1: Scope documented and confirmed annually
- 12.5.2: Scope validation performed when environment changes

**12.6** — Security awareness education is an ongoing activity.
- 12.6.1: Security awareness program implemented
- 12.6.2: Security awareness training upon hire and annually

**12.7** — Personnel are screened to reduce risks from insider threats.

**12.8** — Risk associated with TPSP relationships is managed.
- 12.8.1: TPSPs with CHD access identified
- 12.8.2: TPSP agreements include PCI DSS acknowledgment
- 12.8.3: TPSP PCI DSS status monitored annually
- 12.8.4: TPSP information maintained
- 12.8.5: TPSPs used for CHD storage/processing/transmission are PCI DSS compliant

**12.9** — Security incidents that could impact the CDE are detected and responded to.

**12.10** — Business-as-usual (BAU) requirements for PCI DSS are implemented.

**12.11** — Additional requirements for service providers only.
- 12.11.1: Service providers support customer PCI DSS compliance
- 12.11.2: Service providers maintain PCI DSS compliance program
- 12.11.3: Service providers notify customers of security incidents
- 12.11.4: Service providers notify customers of control changes
- 12.11.5: Service providers provide AOC upon request
