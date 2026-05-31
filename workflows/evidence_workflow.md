# PCI DSS 4.0 Evidence Workflow

## Purpose
Standardize the collection, validation, storage, and retrieval of PCI DSS audit evidence.

## Evidence Lifecycle

### 1. Evidence Request
**Trigger:** Assessment phase begins
**Owner:** AI Agent / QSA
**Actions:**
- Generate evidence request list per requirement
- Specify evidence type, format, and date range
- Assign request to entity POC
- Set submission deadline

### 2. Evidence Collection
**Trigger:** Evidence request issued
**Owner:** Entity POC / Technical Team
**Actions:**
- Collect evidence from systems and processes
- Ensure evidence is within assessment period
- Sanitize evidence (remove actual CHD if possible)
- Hash files for integrity verification
- Upload to secure evidence repository

### 3. Evidence Intake
**Trigger:** Evidence submitted
**Owner:** AI Agent
**Actions:**
- Verify file integrity (hash check)
- Extract metadata (date, source, collector)
- Assign evidence ID
- Link to requirement and control
- Store in evidence management system

### 4. Evidence Validation
**Trigger:** Evidence intake complete
**Owner:** AI Agent
**Actions:**
- Assess evidence strength (Strong/Medium/Weak/Invalid)
- Check evidence completeness
- Verify evidence relevance to requirement
- Validate evidence dates
- Flag issues (outdated, incomplete, irrelevant)

### 5. Evidence Review
**Trigger:** Validation complete
**Owner:** QSA
**Actions:**
- Review AI validation results
- Examine flagged evidence
- Request supplemental evidence if needed
- Accept or reject evidence

### 6. Evidence Storage
**Trigger:** Evidence accepted
**Owner:** AI Agent / Evidence Manager
**Actions:**
- Store in secure, access-controlled repository
- Maintain chain of custody
- Set retention period (minimum 1 year)
- Create backup copies

### 7. Evidence Retrieval
**Trigger:** Report writing or audit inquiry
**Owner:** AI Agent / QSA
**Actions:**
- Search evidence by requirement, date, or system
- Retrieve evidence with metadata
- Maintain access logs

### 8. Evidence Disposition
**Trigger:** Retention period expired
**Owner:** Entity / QSA
**Actions:**
- Securely destroy evidence per policy
- Document disposition
- Maintain disposition records

## Evidence Types and Requirements

| Evidence Type | Format | Strength | Retention |
|--------------|--------|----------|-----------|
| System Configuration | JSON/XML/Export | Strong | 1 year |
| Vulnerability Scan | PDF/XML/CSV | Strong | 1 year |
| Penetration Test | PDF | Strong | 1 year |
| Audit Logs | CSV/JSON/Raw | Strong | 1 year |
| SIEM Reports | PDF/Dashboard | Strong | 1 year |
| Screenshots | PNG/JPG | Medium | 1 year |
| Policies | PDF/DOCX | Medium | 1 year |
| Procedures | PDF/DOCX | Medium | 1 year |
| Signed Attestations | PDF | Medium | 1 year |
| Interview Notes | DOCX/TXT | Weak | 1 year |

## Evidence Quality Checklist
- [ ] Evidence is dated within assessment period
- [ ] Evidence source is identified
- [ ] Evidence is relevant to specific requirement
- [ ] Evidence is complete (all required elements present)
- [ ] Evidence has not been modified (hash verified)
- [ ] Evidence is readable and accessible
- [ ] Evidence is properly labeled with evidence ID
- [ ] Chain of custody is documented

## AI Agent Automation
1. **Auto-Request:** Generate evidence requests from requirement mapping
2. **Auto-Validate:** Batch-validate evidence strength and completeness
3. **Auto-Link:** Link evidence to controls and requirements
4. **Auto-Flag:** Identify outdated, incomplete, or weak evidence
5. **Auto-Index:** Generate evidence index and cross-reference
