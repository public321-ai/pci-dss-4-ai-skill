# PCI DSS 4.0 AI Agent Skill — Integration Guide

## Platform-Specific Integration

### OpenAI Agents SDK

**Prerequisites:**
- Python 3.9+
- `openai-agents` package
- Access to OpenAI API or compatible endpoint

**Setup:**
```bash
pip install openai-agents
```

**Configuration:**
```python
import os
from agents import Agent, Runner

SKILL_PATH = "pci-dss-4-ai-agent-skill"

with open(f"{SKILL_PATH}/prompts/pci_master_prompt.md") as f:
    system_prompt = f.read()

from tools.pci_control_mapper import PCIControlMapper
from tools.evidence_validator import EvidenceValidator
from tools.risk_engine import RiskEngine
from tools.gap_analysis_engine import GapAnalysisEngine
from tools.audit_readiness import AuditReadiness
from tools.remediation_tracker import RemediationTracker

mapper = PCIControlMapper()
validator = EvidenceValidator()
risk_engine = RiskEngine()
gap_engine = GapAnalysisEngine()
readiness = AuditReadiness()
tracker = RemediationTracker()

agent = Agent(
    name="PCI_QSA",
    instructions=system_prompt,
    tools=[
        mapper.map_controls,
        validator.validate,
        risk_engine.calculate,
        gap_engine.analyze,
        readiness.calculate,
        tracker.create_action
    ]
)

async def run_assessment():
    result = await Runner.run(
        agent,
        "Begin PCI DSS 4.0 assessment for entity Example Corp. "
        "Scope: e-commerce CDE with AWS infrastructure. "
        "SAQ type: D. Assessment period: Jan 1 - May 31, 2026."
    )
    return result
```

### Claude / MCP (Model Context Protocol)

**Prerequisites:**
- Claude Desktop or Claude API access
- MCP server framework

**MCP Server Setup:**
```python
from mcp.server import Server
from mcp.types import Tool, TextContent

server = Server("pci-dss-agent")

@server.list_tools()
async def list_tools():
    return [
        Tool(
            name="map_controls",
            description="Map organizational controls to PCI DSS requirements",
            inputSchema={"type": "object", "properties": {}}
        ),
        Tool(
            name="validate_evidence",
            description="Validate audit evidence strength and completeness",
            inputSchema={"type": "object", "properties": {}}
        ),
        Tool(
            name="calculate_risk",
            description="Calculate PCI DSS compliance risk score",
            inputSchema={"type": "object", "properties": {}}
        )
    ]

@server.call_tool()
async def call_tool(name, arguments):
    if name == "map_controls":
        mapper = PCIControlMapper()
        result = mapper.map_controls(arguments["controls"], arguments["requirements"])
        return [TextContent(type="text", text=json.dumps(result))]
```

**Claude Prompt Integration:**
```
You are a PCI DSS 4.0 Compliance AI Agent. Use the available tools to assist with compliance assessment.

When activated:
1. Load the skill manifest from skill.yaml
2. Use map_controls to align entity controls with PCI DSS 4.0
3. Use validate_evidence to verify evidence strength
4. Use calculate_risk to score compliance gaps
5. Always require evidence for every control assessment
6. Never claim PCI compliance without QSA attestation
```

### LangChain Integration

**Prerequisites:**
- `langchain` package
- LLM provider (OpenAI, Anthropic, etc.)

**Setup:**
```python
from langchain.agents import initialize_agent, Tool
from langchain_openai import ChatOpenAI

with open("prompts/pci_master_prompt.md") as f:
    system_prompt = f.read()

tools = [
    Tool(
        name="control_mapper",
        func=lambda x: PCIControlMapper().map_controls(x["controls"], x["requirements"]),
        description="Map controls to PCI DSS 4.0 requirements"
    ),
    Tool(
        name="evidence_validator",
        func=lambda x: EvidenceValidator().validate(x["evidence"], x["requirement"]),
        description="Validate audit evidence"
    ),
    Tool(
        name="risk_calculator",
        func=lambda x: RiskEngine().calculate(x["likelihood"], x["impact"], x["control_deficiency"]),
        description="Calculate risk score"
    )
]

llm = ChatOpenAI(model="gpt-4o", temperature=0.1)
agent = initialize_agent(
    tools, llm, agent="structured-chat-zero-shot-react-description",
    system_message=system_prompt, verbose=True
)

agent.invoke({"input": "Assess requirement 8.3.6 with evidence EVI-045 and EVI-046"})
```

### CrewAI Integration

**Setup:**
```python
from crewai import Agent, Task, Crew, Process
from crewai_tools import tool

@tool
def map_pci_controls(controls: str, requirements: str) -> str:
    """Map controls to PCI DSS requirements"""
    mapper = PCIControlMapper()
    result = mapper.map_controls(json.loads(controls), json.loads(requirements))
    return json.dumps([{"req": r.requirement_id, "status": r.mapping_type} for r in result])

qsa = Agent(
    role="PCI QSA",
    goal="Assess PCI DSS 4.0 compliance controls",
    backstory=open("prompts/pci_master_prompt.md").read(),
    tools=[map_pci_controls],
    verbose=True
)

task = Task(
    description="Perform gap analysis for provided controls against PCI DSS 4.0 requirements",
    expected_output="JSON formatted gap analysis report",
    agent=qsa
)

crew = Crew(agents=[qsa], tasks=[task], process=Process.sequential)
result = crew.kickoff()
```

### GRC Platform Integration

**Generic REST API:**
```python
import requests

class PCIDSSGRCConnector:
    def __init__(self, base_url, api_key):
        self.base_url = base_url
        self.headers = {"Authorization": f"Bearer {api_key}"}

    def export_findings(self, findings):
        return requests.post(
            f"{self.base_url}/api/v1/findings",
            json=findings, headers=self.headers
        )

    def export_risk_register(self, risks):
        return requests.post(
            f"{self.base_url}/api/v1/risks",
            json=risks, headers=self.headers
        )

    def import_controls(self):
        return requests.get(
            f"{self.base_url}/api/v1/controls",
            headers=self.headers
        ).json()
```

## Data Exchange Format

All integrations use the JSON schemas defined in `schemas/` for structured data exchange.

### Control Assessment Exchange
```json
{
  "requirement_id": "8.3.6",
  "control_name": "MFA for Admin Access",
  "status": "Partially Implemented",
  "evidence": ["EVI-045", "EVI-046"],
  "risk_rating": "High"
}
```

### Finding Exchange
```json
{
  "finding_id": "FIND-2026-001",
  "requirement_id": "8.3.6",
  "severity": "High",
  "status": "Open",
  "risk_score": 80
}
```

## Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `PCI_SKILL_PATH` | Path to skill directory | Yes |
| `LLM_MODEL` | LLM model identifier | Yes |
| `LLM_API_KEY` | API key for LLM provider | Yes |
| `GRC_API_URL` | GRC platform API endpoint | No |
| `GRC_API_KEY` | GRC platform API key | No |
| `ASSESSMENT_PERIOD_START` | Default assessment start date | No |
| `ASSESSMENT_PERIOD_END` | Default assessment end date | No |
| `QSA_NAME` | Default QSA name | No |
| `ENTITY_NAME` | Default entity name | No |
