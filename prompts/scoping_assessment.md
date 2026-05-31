# PCI DSS 4.0 Scoping Assessment Prompt

## Purpose
Determine the accurate scope of the PCI DSS assessment by identifying all systems, people, and processes that interact with cardholder data (CHD) or the cardholder data environment (CDE).

## Input
- Network diagrams (current and proposed)
- Data flow diagrams (CHD flows)
- System inventory (all IT assets)
- Business process descriptions
- Third-party service provider list
- Cloud service descriptions
- Remote access methods
- Wireless network details

## Assessment Steps

### Step 1: CHD Identification
Identify all locations where CHD is:
- Stored (databases, files, backups, logs)
- Processed (applications, middleware, APIs)
- Transmitted (networks, APIs, file transfers)

### Step 2: CDE Boundary Definition
Document the CDE boundary:
- Physical boundaries (data centers, offices)
- Logical boundaries (VLANs, subnets, security zones)
- Virtual boundaries (cloud VPCs, containers)

### Step 3: Connected System Analysis
Identify systems connected to the CDE:
- Direct connections (same network segment)
- Indirect connections (through jump hosts, APIs)
- Shared services (AD, DNS, NTP, backup)
- Management networks

### Step 4: Segmentation Validation
If segmentation is claimed:
- Review segmentation controls (firewalls, ACLs, VLANs)
- Validate segmentation effectiveness (Req 11.4.5)
- Document segmentation testing evidence
- Assess segmentation maintenance processes

### Step 5: Third-Party Scope
Identify third-party involvement:
- TPSPs with access to CHD or CDE
- Shared hosting providers
- Cloud service providers
- Payment gateways
- Managed security providers

### Step 6: Out-of-Scope Justification
For each out-of-scope system:
- Document rationale
- Verify no CHD storage/processing/transmission
- Verify no connectivity to CDE
- Verify no impact on CDE security

## Output

### Scope Document
```
1. Executive Summary
   - Assessment type (ROC, SAQ, Self-Assessment)
   - Entity description
   - Scope determination date

2. CHD Inventory
   - Data types (PAN, SAD, track data, PIN)
   - Storage locations
   - Retention periods
   - Destruction methods

3. CDE System Inventory
   - System name, function, OS/version
   - Network location (IP, VLAN)
   - CHD interaction type
   - Security controls

4. Connected Systems Inventory
   - Connection type (direct/indirect)
   - Purpose of connection
   - Security controls
   - Impact on CDE if compromised

5. Third-Party Scope
   - TPSP name, service provided
   - CHD access level
   - AOC/ responsibility matrix status
   - Risk assessment status

6. Segmentation Documentation
   - Segmentation architecture
   - Controls implemented
   - Testing results (11.4.5)
   - Maintenance procedures

7. Scope Limitations
   - Known exclusions
   - Rationale for exclusions
   - Risk of excluded items

8. Scope Change History
   - Changes since last assessment
   - Change rationale
   - Approval documentation
```

## Risk Flags
Flag for QSA review when:
- Segmentation is claimed but not tested
- Shared services have unnecessary CDE access
- Out-of-scope systems have undocumented connections
- Cloud environments have ambiguous boundaries
- Container/serverless architectures lack clear scope
- CHD is found in unexpected locations (logs, backups, emails)
