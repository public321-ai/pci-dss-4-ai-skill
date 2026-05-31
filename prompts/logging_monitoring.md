# PCI DSS 4.0 Logging and Monitoring Review Prompt

## Purpose
Evaluate logging, monitoring, and alerting capabilities against Requirement 10 to ensure that all access to CHD and CDE systems is logged, monitored, and reviewed for security events.

## Input
- Logging policies and procedures
- SIEM/Log management configurations
- Log samples (sanitized)
- Monitoring and alerting configurations
- Log review documentation
- Incident response records
- Time synchronization configurations (NTP)
- Log retention policies

## Assessment Areas

### Requirement 10.2: Audit Logs
- **10.2.1:** User identification recorded
- **10.2.2:** Event type recorded
- **10.2.3:** Date and time recorded
- **10.2.4:** Success or failure indication recorded
- **10.2.5:** Event origin recorded
- **10.2.6:** Identity/name of affected data/resource recorded
- **10.2.7:** System component origin recorded

### Requirement 10.3: Audit Log Content
- **10.3.1:** User identification
- **10.3.2:** Event type
- **10.3.3:** Date and time
- **10.3.4:** Success or failure
- **10.3.5:** Event origin
- **10.3.6:** Identity/name of affected data/resource

### Requirement 10.4: Time Synchronization
- **10.4.1:** Critical clocks synchronized
- **10.4.2:** Time data protected
- **10.4.3:** Time settings accessible only to authorized personnel

### Requirement 10.5: Log Protection
- **10.5.1:** Logs readable only by authorized personnel
- **10.5.2:** Log files protected from modification
- **10.5.3:** Log files backed up to centralized server
- **10.5.4:** File integrity monitoring on log files

### Requirement 10.6: Log Reviews
- **10.6.1:** Log reviews performed for all system components
- **10.6.2:** Exceptions and anomalies investigated
- **10.6.3:** Log review coverage includes security events

### Requirement 10.7: Retention
- **10.7.1:** Audit logs retained for at least one year
- **10.7.2:** At least three months immediately available

## Evaluation Criteria

### Logging Maturity
| Level | Criteria |
|-------|----------|
| 1 | Local logs only, no centralization |
| 2 | Centralized logging, manual review |
| 3 | SIEM implemented, scheduled reviews |
| 4 | Automated alerting, correlation rules |
| 5 | UEBA, SOAR integration, predictive analytics |

### Critical Log Sources
- Firewalls (all CDE boundary firewalls)
- IDS/IPS systems
- Authentication systems (AD, LDAP, RADIUS)
- CDE servers (OS logs, application logs)
- Database audit logs
- Wireless access points
- Physical access controls
- FIM systems
- Cloud platform logs (AWS CloudTrail, Azure Monitor, GCP Cloud Audit)

## Output

### Logging and Monitoring Assessment
```
1. Log Generation
   - Coverage of in-scope systems
   - Required data elements present
   - Log format and completeness

2. Log Protection
   - Access controls on logs
   - Integrity protection (FIM)
   - Backup and retention

3. Time Synchronization
   - NTP configuration
   - Time zone handling
   - Clock accuracy

4. Log Review Process
   - Review frequency
   - Review scope
   - Exception handling
   - Documentation

5. Monitoring and Alerting
   - Real-time alerting
   - Alert thresholds
   - Escalation procedures
   - False positive management

6. Incident Response Integration
   - Log availability for investigations
   - Chain of custody
   - Forensic readiness

7. Findings and Recommendations
```

## Red Flags
- Missing logs for CDE systems
- Logs that can be modified by administrators
- No centralized log storage
- Time synchronization failures
- Log reviews not performed
- No alerting on critical security events
- Logs retained less than one year
- Cloud environments without audit logging enabled
