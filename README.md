# PCI DSS 4.0 AI Agent Skill

> **Domain:** Payment Card Industry Data Security Standard (PCI DSS) v4.0  
> **Role:** PCI QSA / AI Systems Architect / GRC Developer  
> **Version:** 1.0.0  
> **License:** Proprietary / Internal Use

---

## 🚀 Overview

### Purpose
This skill package enables AI agents to support PCI DSS 4.0 compliance assessments, control validation, evidence review, audit readiness, and remediation tracking across cardholder data environments (CDE), payment systems, supporting infrastructure, and third-party service providers.

### Target Platforms
- OpenAI Agents
- Claude / MCP (Model Context Protocol)
- LangChain
- CrewAI
- AutoGen
- Enterprise GRC Platforms

### Key Capabilities
| Capability | Description |
|------------|-------------|
| PCI Requirement Mapping | Map organizational controls to PCI DSS 4.0 requirements |
| Gap Analysis | Identify control deficiencies against requirements |
| Risk Assessment | Evaluate compliance risks using structured methodology |
| Evidence Validation | Validate audit evidence strength and completeness |
| Audit Readiness | Measure preparedness for QSA assessment |
| Compensating Controls Review | Evaluate alternative control implementations |
| Vulnerability Management Review | Assess vulnerability scan and patch management |
| Third-Party Assessment | Evaluate TPSP compliance posture |
| Remediation Tracking | Track corrective actions to closure |
| Compliance Reporting | Generate structured assessment reports |

---

## 📁 Repository Structure

```
pci-dss-4-ai-agent-skill/
│
├── README.md                          # This file
├── skill.yaml                         # Skill manifest for AI platforms
│
├── prompts/                           # LLM system prompts
│   ├── pci_master_prompt.md
│   ├── pci_requirements_overview.md
│   ├── scoping_assessment.md
│   ├── risk_assessment.md
│   ├── vulnerability_management.md
│   ├── access_control_review.md
│   ├── logging_monitoring.md
│   ├── evidence_validation.md
│   ├── audit_readiness.md
│   └── gap_analysis.md
│
├── schemas/                           # JSON schemas for structured data
│   ├── pci_control.schema.json
│   ├── risk_register.schema.json
│   ├── evidence.schema.json
│   ├── finding.schema.json
│   ├── remediation.schema.json
│   └── compliance_report.schema.json
│
├── mappings/                          # Cross-framework mappings
│   ├── pci_to_iso27001.json
│   ├── pci_to_nist_csf.json
│   ├── pci_to_cis_controls.json
│   ├── pci_to_soc2.json
│   ├── pci_to_gdpr.json
│   └── pci_to_hipaa.json
│
├── tools/                             # Python automation scripts
│   ├── pci_control_mapper.py
│   ├── evidence_validator.py
│   ├── risk_engine.py
│   ├── gap_analysis_engine.py
│   ├── audit_readiness.py
│   └── remediation_tracker.py
│
├── workflows/                         # Process workflows
│   ├── assessment_workflow.md
│   ├── evidence_workflow.md
│   ├── audit_workflow.md
│   └── remediation_workflow.md
│
├── examples/                          # Sample outputs
│   ├── sample_gap_analysis.md
│   ├── sample_assessment.md
│   ├── sample_audit_report.md
│   ├── sample_evidence_pack.md
│   └── sample_remediation_plan.md
│
├── templates/                         # Report templates
│   ├── roc_template.md
│   ├── risk_register_template.md
│   ├── finding_template.md
│   └── remediation_template.md
│
├── knowledge/                         # Domain knowledge base
│   ├── pci_requirements.md
│   ├── testing_procedures.md
│   ├── compensating_controls.md
│   └── best_practices.md
│
└── docs/                              # Documentation
    ├── architecture.md
    ├── workflow.md
    ├── integration_guide.md
    └── api_spec.md
```

---

## 🧠 Quick Start

### 1. Load the Skill
Import `skill.yaml` into your AI agent platform:

```yaml
# For OpenAI Agents
from agents import Agent
agent = Agent(
    name="PCI_QSA_Agent",
    instructions=open("prompts/pci_master_prompt.md").read(),
    tools=[pci_control_mapper, evidence_validator, risk_engine]
)
```

```python
# For LangChain
from langchain.agents import initialize_agent
tools = load_tools(["pci_control_mapper", "evidence_validator"])
agent = initialize_agent(tools, llm, agent="zero-shot-react-description")
```

### 2. Run an Assessment
```python
from tools.gap_analysis_engine import GapAnalysisEngine

engine = GapAnalysisEngine()
results = engine.analyze(
    controls=organization_controls,
    requirements=pci_dss_v4_requirements,
    evidence=audit_evidence
)
```

### 3. Generate Reports
```python
from tools.audit_readiness import AuditReadiness

readiness = AuditReadiness()
score = readiness.calculate(controls, evidence, testing_coverage)
report = readiness.generate_report(score)
```

---

## 🔒 Guardrails & Constraints

| Rule | Enforcement |
|------|-------------|
| **Never claim compliance** | Agent must never state an organization is "PCI compliant" without QSA attestation |
| **Require evidence** | Every control assessment must reference verifiable evidence |
| **Maintain traceability** | All findings must link to requirements, evidence, and risk ratings |
| **Identify scope limitations** | Clearly document what is in-scope vs. out-of-scope |
| **Escalate uncertainty** | Flag ambiguous findings for human QSA review |

---

## 📊 Maturity Model

| Level | Name | Characteristics |
|-------|------|-----------------|
| 1 | Initial | Ad hoc controls, reactive approach |
| 2 | Developing | Basic PCI processes, partial documentation |
| 3 | Defined | Documented controls, procedures, and responsibilities |
| 4 | Managed | Regular monitoring, testing, and metrics-driven |
| 5 | Optimized | Continuous compliance, automation, and predictive analytics |

---

## 🤝 Contributing

This skill is designed for internal GRC and security teams. All changes should be reviewed by a certified PCI QSA before deployment in production assessment contexts.

---

## 📚 References

- [PCI DSS v4.0 Standard](https://www.pcisecuritystandards.org/document_library/)
- [PCI DSS v4.0 ROC Reporting Template](https://www.pcisecuritystandards.org/)
- [SAQ Instructions and Guidelines](https://www.pcisecuritystandards.org/)
- [Compensating Controls Template](https://www.pcisecuritystandards.org/)

---

**Disclaimer:** This AI skill is a decision-support tool. It does not replace a certified PCI QSA. All compliance determinations must be made by qualified assessors.
