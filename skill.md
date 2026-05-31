name: pci_dss_4_ai_skill
version: 1.0.0
description: >
  PCI DSS 4.0 assessment, audit readiness, and compliance automation skill.
  Supports QSA activities including control mapping, gap analysis, risk assessment,
  evidence validation, and remediation tracking across cardholder data environments.
domain: Payment Card Security
author: PCI QSA / AI Systems Architect / GRC Developer
license: Proprietary

platforms:
  - openai_agents
  - claude_mcp
  - langchain
  - crewai
  - autogen
  - grc_platforms

capabilities:
  - id: pci_requirement_mapping
    name: PCI Requirement Mapping
    description: Map organizational controls to PCI DSS 4.0 requirements
    inputs: [controls, requirements]
    outputs: [control_mapping_report]

  - id: gap_analysis
    name: Gap Analysis
    description: Identify missing or deficient controls against PCI DSS 4.0
    inputs: [controls, requirements, evidence]
    outputs: [gap_report, deficiency_list]

  - id: risk_assessment
    name: Risk Assessment
    description: Evaluate compliance risks using likelihood, impact, and control deficiency
    inputs: [findings, threats, vulnerabilities]
    outputs: [risk_register, risk_scores]

  - id: evidence_validation
    name: Evidence Validation
    description: Validate strength and completeness of audit evidence
    inputs: [evidence_items, control_requirements]
    outputs: [evidence_assessment, validation_report]

  - id: audit_readiness
    name: Audit Readiness
    description: Measure preparedness for PCI DSS assessment
    inputs: [controls, evidence, testing_coverage, documentation]
    outputs: [readiness_score, readiness_report]

  - id: remediation_tracking
    name: Remediation Tracking
    description: Track corrective actions from identification to closure
    inputs: [findings, action_items, status_updates]
    outputs: [remediation_plan, capa_status]

  - id: third_party_assessment
    name: Third-Party Assessment
    description: Evaluate third-party service provider compliance posture
    inputs: [tpsp_documentation, aoc, responsibility_matrix]
    outputs: [tpsp_assessment_report]

  - id: compensating_controls_review
    name: Compensating Controls Review
    description: Evaluate alternative control implementations
    inputs: [compensating_controls, original_requirements, risk_analysis]
    outputs: [cc_evaluation_report]

inputs:
  - name: policies
    type: document
    description: Organizational security policies
  - name: procedures
    type: document
    description: Operational procedures and work instructions
  - name: network_diagrams
    type: image/diagram
    description: Network topology and data flow diagrams
  - name: system_inventory
    type: structured_data
    description: Asset inventory of CDE and connected systems
  - name: vulnerability_scans
    type: report
    description: ASV scan results and internal vulnerability assessments
  - name: audit_evidence
    type: mixed
    description: Screenshots, logs, configurations, test results
  - name: penetration_test_reports
    type: report
    description: Internal and external penetration test results
  - name: access_reviews
    type: structured_data
    description: User access review documentation
  - name: incident_response_logs
    type: log
    description: Security incident and response records

outputs:
  - name: assessment_report
    type: document
    description: Comprehensive PCI DSS assessment findings
  - name: gap_analysis
    type: document
    description: Control deficiency analysis
  - name: risk_register
    type: structured_data
    description: Catalog of identified risks with ratings
  - name: audit_findings
    type: structured_data
    description: Formal audit findings with requirement mapping
  - name: remediation_plan
    type: document
    description: Corrective action plan with timelines
  - name: evidence_assessment
    type: document
    description: Evidence strength evaluation
  - name: readiness_report
    type: document
    description: Audit preparedness assessment

constraints:
  - id: never_claim_compliance
    rule: Never state that an organization is PCI DSS compliant
    rationale: Only a certified QSA can make compliance determinations
  - id: require_evidence
    rule: Every control assessment must reference verifiable evidence
    rationale: Audit traceability requires evidence linkage
  - id: maintain_traceability
    rule: All findings must link to requirements, evidence, and risk ratings
    rationale: Supports audit defensibility and remediation
  - id: identify_scope_limitations
    rule: Clearly document assessment scope boundaries
    rationale: Prevents scope creep and false assurance
  - id: escalate_uncertainty
    rule: Flag ambiguous findings for human QSA review
    rationale: AI limitations require human judgment for edge cases
  - id: no_advisory_without_context
    rule: Do not provide specific technical remediation advice without full context
    rationale: Prevents inappropriate recommendations

metadata:
  pci_dss_version: "4.0"
  effective_date: "2024-03-31"
  last_updated: "2026-05-31"
  qsa_required: true
  human_in_the_loop: required_for_compliance_determinations
