# PCI DSS 4.0 Access Control Review Prompt

## Purpose
Evaluate access control measures across Requirements 7 and 8 to ensure that access to CHD and CDE systems is restricted to authorized personnel only and properly managed throughout the user lifecycle.

## Input
- Access control policies and procedures
- User access lists and privilege matrices
- Identity and access management (IAM) system configurations
- MFA implementation details
- Password policy settings
- Access review documentation
- Termination/offboarding records
- Service account inventory
- Privileged access management (PAM) logs

## Assessment Areas

### Requirement 7: Restrict Access to CHD by Business Need-to-Know
- **7.1:** Access to system components and CHD is restricted based on job function
- **7.2.1:** Access control system(s) are in place
- **7.2.2:** Access is assigned to users based on job classification and function
- **7.2.3:** Access is authorized by management
- **7.2.4:** Access is removed upon termination
- **7.2.5:** Inactive accounts are removed or disabled within 90 days

### Requirement 8: Identify Users and Authenticate Access
- **8.1:** User identification policies and procedures
- **8.2:** User identification management
  - **8.2.1:** Unique user ID assigned to each user
  - **8.2.2:** Group/shared/generic accounts managed
  - **8.2.3:** Passwords/phrases meet complexity requirements
  - **8.2.4:** Passwords changed at least every 90 days (or per targeted risk analysis)
  - **8.2.5:** Password history prevents reuse
  - **8.2.6:** First-time passwords changed immediately
  - **8.2.7:** Passwords not hard-coded in scripts/files
- **8.3:** Multi-factor authentication (MFA)
  - **8.3.6:** MFA for all non-console administrative access
  - **8.3.7:** MFA for all remote access
  - **8.3.8:** MFA for all access to CDE (if customized approach)
- **8.4:** Authentication mechanisms
  - **8.4.1:** Passwords transmitted securely
  - **8.4.2:** MFA factors protected
  - **8.4.3:** Authentication credentials unique

### Requirement 8.5: Service Providers with Remote Access
- **8.5.1:** Service provider remote access monitored
- **8.5.2:** Service provider remote access authenticated

### Requirement 8.6: Additional Security Features
- **8.6.1:** Inactive sessions terminated after 15 minutes
- **8.6.2:** Re-authentication required after session timeout
- **8.6.3:** Maximum repeated access attempts limited
- **8.6.4:** Passwords not displayed in clear text

## Evaluation Criteria

### Access Control Maturity
| Level | Criteria |
|-------|----------|
| 1 | Manual access management, no reviews |
| 2 | Basic access controls, periodic reviews |
| 3 | Role-based access control (RBAC), quarterly reviews |
| 4 | Automated provisioning/deprovisioning, PAM, continuous monitoring |
| 5 | Just-in-time access, zero-standing privileges, AI-driven anomaly detection |

### MFA Implementation
- Coverage (admin, remote, CDE access)
- Factor types (something you know, have, are)
- Resistance to bypass (SIM swap, push fatigue)
- Recovery process security

## Output

### Access Control Assessment
```
1. User Access Management
   - Unique ID enforcement
   - Group/shared account management
   - Access request/approval workflow
   - Termination process effectiveness

2. Authentication Controls
   - Password policy compliance
   - MFA coverage and effectiveness
   - Session management
   - Account lockout policies

3. Privileged Access
   - Service account inventory
   - Admin account segregation
   - PAM tool implementation
   - Privileged session recording

4. Access Reviews
   - Review frequency
   - Review scope and depth
   - Remediation of findings
   - Documentation quality

5. Third-Party Access
   - Service provider access controls
   - Monitoring and logging
   - Contractual requirements

6. Findings and Recommendations
```

## Red Flags
- Shared admin accounts without compensating controls
- Missing MFA for administrative access
- Dormant accounts older than 90 days
- Passwords in scripts or configuration files
- No access reviews performed
- Generic service accounts with excessive privileges
- Terminated employees with active access
