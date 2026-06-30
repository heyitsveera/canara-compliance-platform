# Architecture Documentation

## System Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                    PRESENTATION LAYER                           │
│  Next.js 14 · TypeScript · Tailwind CSS · Recharts              │
│  Dashboard · Regulations · MAPs · Validation · Audit · Graph    │
└─────────────────────┬───────────────────────────────────────────┘
                      │ HTTP/REST (localhost:3000 → localhost:8000)
┌─────────────────────▼───────────────────────────────────────────┐
│                     API LAYER (FastAPI)                         │
│  /api/dashboard  /api/regulations  /api/maps                   │
│  /api/validation  /api/audit  /api/departments  /api/alerts     │
└──────┬──────────────────────────────────────┬────────────────────┘
       │                                      │
┌──────▼──────────────────┐    ┌─────────────▼──────────────────┐
│   AGENT ORCHESTRATION   │    │       DATA LAYER               │
│   LangGraph Workflows   │    │  PostgreSQL (primary)          │
│                         │    │  ChromaDB (vectors/RAG)         │
│  ┌─────────────────┐    │    │  File System (uploads)         │
│  │ Ingest Agent    │    │    └────────────────────────────────┘
│  │ Analysis Agent  │    │
│  │ Change Detect.  │    │    ┌────────────────────────────────┐
│  │ MAP Generation  │    │    │   LOCAL AI (Ollama)            │
│  │ Dept Assignment │◄───┼────►  Qwen2.5:7b / Llama3.1:8b    │
│  │ Validation      │    │    │  nomic-embed-text              │
│  │ Escalation      │    │    │  100% Offline · No API Keys   │
│  │ Audit Agent     │    │    └────────────────────────────────┘
│  └─────────────────┘    │
└─────────────────────────┘
```

## LangGraph Agent Workflow

```
Document Upload
      │
      ▼
[1] INGEST NODE
    • PyMuPDF / pdfplumber / python-docx
    • Extract text, metadata, page count
    • Detect authority (RBI/SEBI/NPCI)
      │
      ▼
[2] ANALYSIS NODE  ←── Ollama (Qwen2.5)
    • Extract obligations
    • Identify risk levels
    • Determine impacted departments
    • Generate AI explanation
      │
      ▼
[3] CHANGE DETECTION NODE  ←── Ollama (Qwen2.5)
    • Compare with previous version (if exists)
    • Detect additions, modifications, removals
    • Assess net compliance impact
      │
      ▼
[4] MAP GENERATION NODE  ←── Ollama (Qwen2.5)
    • Convert each obligation to MAP
    • Define: Action, Owner, Deadline, Success Criteria
    • Assign risk level and priority
      │
      ▼
[5] DEPARTMENT ASSIGNMENT NODE
    • Keyword-based + AI routing
    • Assign to primary + secondary departments
    • Rule-based validation
      │
      ▼
[6] ESCALATION CHECK NODE
    • Check if immediate alerts needed
    • Flag critical risk with tight deadlines
    • Generate alert records
      │
      ▼
[7] FINALIZE NODE
    • Persist all results to PostgreSQL
    • Add to ChromaDB vector store
    • Update regulation status → ANALYZED
      │
      ▼
    COMPLETE
```

## Database Schema

```sql
users
  id, email, name, role, department, hashed_password, is_active

regulations
  id, title, authority, circular_number, effective_date
  file_path, file_type, status, is_synthetic
  summary, obligations(JSON), risk_level
  impacted_departments(JSON), ai_explanation
  previous_version_id, changes_detected(JSON)

maps (Measurable Action Points)
  id, regulation_id(FK)
  title, description, action
  owner_department, owner_name, deadline
  success_criteria, risk_level, risk_score
  status, priority, progress_percentage
  ai_explanation, approved_by, approved_at, notes

evidences
  id, map_id(FK), file_name, file_path, file_type
  uploaded_by, uploaded_at
  validation_result, validation_score
  validation_details(JSON), ai_explanation

audit_logs
  id, regulation_id(FK), action, actor, details(JSON), timestamp

alerts
  id, alert_type, severity, title, description
  map_id(FK), is_read, created_at, resolved_at
```

## Risk Calculation

```
Risk Score = Impact × Likelihood × Delay Factor × Progress Reduction

Impact:
  Critical = 4, High = 3, Medium = 2, Low = 1

Likelihood:
  Very Likely = 4, Likely = 3, Possible = 2, Unlikely = 1

Delay Factor:
  Overdue: 1.0 + (days_overdue × 0.1)
  < 7 days remaining: 1.5
  < 30 days remaining: 1.2
  Otherwise: 1.0

Progress Reduction:
  1 - (progress_pct / 100) × 0.5

Risk Levels:
  Critical: Score > 30
  High:     Score 20-30
  Medium:   Score 10-19
  Low:      Score < 10
```

## API Reference

### Dashboard
GET /api/dashboard/metrics
Returns all KPIs, charts data, recent regulations, compliance trends

### Regulations
POST /api/regulations/upload        Upload regulation document
GET  /api/regulations/              List all regulations
GET  /api/regulations/{id}          Get regulation with AI analysis

### MAPs
GET  /api/maps/                     List MAPs (filter by dept/status/risk)
POST /api/maps/{id}/approve         Approve MAP (human-in-the-loop)
POST /api/maps/{id}/reject          Reject MAP with reason
PATCH /api/maps/{id}/progress       Update progress percentage

### Validation
POST /api/validation/upload         Upload evidence file

### Audit
GET /api/audit/report               Generate compliance audit report

### Departments
GET /api/departments/               Department workload summary

### Alerts
GET /api/alerts/                    Recent escalation alerts

### Knowledge Graph
GET /api/knowledge-graph            Graph nodes and edges

### Health
GET /api/health                     System health + Ollama status
