# PCI DSS 4.0 Best Practices Knowledge Base

## Scoping Best Practices

### Data Flow Analysis
- Map all CHD flows from entry to destruction
- Identify all systems that store, process, or transmit CHD
- Identify connected systems with access to CDE
- Document shared services and their CDE access

### Segmentation Validation
- Perform annual segmentation testing (Req 11.4.5)
- Test from untrusted networks toward CDE
- Test from corporate network toward CDE
- Document segmentation controls and test results
- Re-test after any network changes

### Scope Reduction
- Minimize CHD storage
- Use tokenization or point-to-point encryption
- Isolate CDE with strong segmentation
- Outsource payment processing where possible

## Evidence Management Best Practices

### Evidence Collection
- Collect evidence continuously, not just before assessment
- Automate evidence collection where possible
- Use version control for policies and procedures
- Maintain evidence in secure, access-controlled repository
- Hash files for integrity verification

### Evidence Quality
- Prefer automated evidence over manual
- Include timestamps and source identification
- Ensure evidence covers entire assessment period
- Document evidence collection methodology
- Maintain chain of custody

### Evidence Organization
- Organize by requirement domain
- Use consistent naming conventions
- Include evidence index with metadata
- Cross-reference evidence to controls and findings
- Maintain evidence retention schedule

## Risk Assessment Best Practices

### Targeted Risk Analysis (Req 12.3.1)
- Perform for each requirement where frequency or approach is customized
- Document risk factors considered
- Include threat intelligence specific to payment industry
- Review and update annually or when environment changes
- Maintain risk analysis documentation

### Risk Scoring
- Use consistent methodology
- Consider likelihood, impact, and control effectiveness
- Document risk acceptance decisions
- Escalate high/critical risks to executive leadership
- Monitor residual risk after compensating controls

## Third-Party Management Best Practices

### TPSP Due Diligence
- Verify TPSP PCI DSS compliance before engagement
- Obtain and review AOC annually
- Maintain responsibility matrix
- Include PCI DSS requirements in contracts
- Monitor TPSP security incidents

### Cloud Service Providers
- Understand shared responsibility model
- Verify CSP PCI DSS compliance scope
- Document which PCI DSS requirements are CSP responsibility
- Monitor CSP compliance status
- Maintain CSP AOC and responsibility documentation

## Vulnerability Management Best Practices

### Patch Management
- Establish patch SLAs (critical: 30 days, high: 60 days)
- Automate patch deployment where possible
- Test patches in non-production environment
- Maintain emergency patch process
- Document patch exceptions

### Scanning
- Perform authenticated scans for accuracy
- Verify scan coverage quarterly
- Review and validate scan results
- Prioritize remediation by risk
- Re-scan after significant changes

### Penetration Testing
- Use qualified, independent testers
- Include internal and external testing
- Test segmentation controls
- Test web applications
- Validate remediation with re-testing

## Access Control Best Practices

### MFA Implementation
- Use phishing-resistant MFA (FIDO2, hardware tokens)
- Avoid SMS-based MFA where possible
- Implement MFA for all CDE access paths
- Monitor for MFA bypass attempts
- Document MFA recovery procedures

### Privileged Access Management
- Implement just-in-time access
- Use privileged access workstations
- Record privileged sessions
- Rotate service account passwords
- Review privileged access quarterly

## Logging and Monitoring Best Practices

### Log Sources
- Firewalls (all CDE boundary)
- IDS/IPS systems
- Authentication systems
- CDE servers (OS and application)
- Database audit logs
- Cloud platform logs
- FIM systems

### SIEM Configuration
- Forward all critical logs to SIEM
- Implement correlation rules
- Configure real-time alerting
- Maintain log integrity
- Review alerts daily

### Log Retention
- Retain audit logs for at least one year
- Keep three months immediately available
- Protect logs from modification
- Back up logs to centralized server
- Test log restoration procedures

## Incident Response Best Practices

### Preparation
- Maintain incident response plan
- Define PCI-specific incident procedures
- Establish communication plan
- Identify forensic resources
- Conduct tabletop exercises

### Detection and Response
- Monitor for payment card industry threats
- Investigate anomalies promptly
- Preserve evidence for forensic analysis
- Notify acquiring bank within required timeframes
- Document all incident response activities

## Compliance Program Best Practices

### Governance
- Establish PCI DSS compliance committee
- Assign executive sponsor
- Define roles and responsibilities
- Allocate adequate resources
- Report compliance status to board

### Continuous Compliance
- Integrate PCI DSS into security operations
- Automate control testing where possible
- Monitor control effectiveness continuously
- Conduct quarterly self-assessments
- Maintain compliance documentation year-round

### Assessment Preparation
- Start preparation 3-6 months before assessment
- Conduct pre-assessment gap analysis
- Organize evidence in advance
- Review previous assessment findings
- Validate scope and applicability
