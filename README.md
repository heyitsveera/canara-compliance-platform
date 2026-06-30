# 🏦 Agentic Regulatory Intelligence & Compliance Platform
### Canara Bank — Hackathon Edition

> An AI-powered Digital Compliance Officer that ingests, understands, tracks, and enforces banking regulations — 100% offline using Ollama.

---

## 🏆 What This Platform Does

| Capability | Description |
|---|---|
| **Ingest** | Processes RBI, SEBI, NPCI circulars (PDF/DOCX/TXT) |
| **Analyze** | AI agents extract obligations and risk levels |
| **Detect Changes** | Compares old vs new regulations, highlights diffs |
| **Generate MAPs** | Converts obligations into Measurable Action Points |
| **Assign Departments** | Routes MAPs to the right banking department |
| **Validate Evidence** | Reviews uploaded proof of compliance |
| **Score Compliance** | Real-time Compliance Readiness Score |
| **Audit Reports** | Generates audit-ready PDF reports |

---

## 🧠 Agent Architecture

```
Regulatory Document
        │
        ▼
┌─────────────────────┐
│  Ingestion Agent    │  → Extracts text, metadata, authority
└────────┬────────────┘
         │
         ▼
┌─────────────────────┐
│  Analysis Agent     │  → Identifies obligations, risk levels, departments
└────────┬────────────┘
         │
         ▼
┌─────────────────────┐
│ Change Detection    │  → Diffs new vs old, flags additions/removals
└────────┬────────────┘
         │
         ▼
┌─────────────────────┐
│  MAP Generation     │  → Action + Owner + Deadline + Success Criteria
└────────┬────────────┘
         │
         ▼
┌─────────────────────┐
│ Dept Assignment     │  → Routes to Compliance/Risk/IT/Ops/etc.
└────────┬────────────┘
         │
         ▼
┌─────────────────────┐
│  Validation Agent   │  → PASS / FAIL / NEEDS REVIEW
└────────┬────────────┘
         │
         ▼
┌─────────────────────┐
│  Escalation Agent   │  → Overdue / High-risk alerts
└────────┬────────────┘
         │
         ▼
┌─────────────────────┐
│    Audit Agent      │  → Reports, trails, readiness scores
└─────────────────────┘
```

---

## 🛠️ Tech Stack

### Backend
- **FastAPI** — REST API server
- **PostgreSQL** — Primary database
- **SQLAlchemy** — ORM
- **LangGraph** — Agent orchestration
- **Ollama** — Local LLM inference (Qwen2.5 / Llama 3.1 / Mistral)
- **ChromaDB** — Vector store for RAG
- **PyMuPDF + pdfplumber** — Document processing
- **python-docx** — DOCX processing

### Frontend
- **Next.js 14** — React framework
- **TypeScript** — Type safety
- **Tailwind CSS** — Styling
- **shadcn/ui** — Component library
- **Recharts** — Charts and visualizations
- **Framer Motion** — Animations

---

## 📁 Folder Structure

```
canara-compliance/
├── backend/
│   ├── agents/
│   │   ├── ingestion_agent.py
│   │   ├── analysis_agent.py
│   │   ├── change_detection_agent.py
│   │   ├── map_generation_agent.py
│   │   ├── department_assignment_agent.py
│   │   ├── validation_agent.py
│   │   ├── escalation_agent.py
│   │   └── audit_agent.py
│   ├── api/
│   │   ├── routes/
│   │   │   ├── regulations.py
│   │   │   ├── maps.py
│   │   │   ├── departments.py
│   │   │   ├── validation.py
│   │   │   ├── audit.py
│   │   │   └── dashboard.py
│   │   └── main.py
│   ├── core/
│   │   ├── config.py
│   │   ├── langgraph_workflow.py
│   │   └── ollama_client.py
│   ├── db/
│   │   ├── database.py
│   │   └── migrations/
│   ├── models/
│   │   └── schemas.py
│   ├── services/
│   │   ├── document_processor.py
│   │   ├── risk_engine.py
│   │   └── compliance_scorer.py
│   └── utils/
│       ├── vector_store.py
│       └── pdf_generator.py
├── frontend/
│   └── src/
│       ├── app/
│       │   ├── page.tsx          (Login)
│       │   ├── dashboard/
│       │   ├── regulations/
│       │   ├── maps/
│       │   ├── departments/
│       │   ├── validation/
│       │   ├── audit/
│       │   └── settings/
│       └── components/
├── data/
│   ├── real/                     (RBI/SEBI/NPCI documents)
│   └── synthetic/                (Generated regulations)
├── scripts/
│   ├── ingest_real_data.py
│   ├── generate_synthetic_data.py
│   └── setup_ollama.sh
└── docs/
    ├── architecture.md
    └── api_reference.md
```

---

## 🚀 Quick Setup

### Prerequisites
- Python 3.11+
- Node.js 18+
- PostgreSQL 15+
- Ollama installed

### 1. Install Ollama & Pull Model
```bash
# Install Ollama
curl -fsSL https://ollama.com/install.sh | sh

# Pull the model (choose one)
ollama pull qwen2.5:7b
# OR
ollama pull llama3.1:8b
# OR
ollama pull mistral:7b
```

### 2. Backend Setup
```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env with your PostgreSQL credentials

# Initialize database
python -m alembic upgrade head

# Generate synthetic dataset
python ../scripts/generate_synthetic_data.py

# Ingest real regulatory documents
python ../scripts/ingest_real_data.py

# Start backend
uvicorn api.main:app --reload --port 8000
```

### 3. Frontend Setup
```bash
cd frontend
npm install
npm run dev
# Open http://localhost:3000
```

### 4. Demo Login
```
Email: compliance@canarabank.com
Password: demo123
```

---

## 🤖 Agent Workflows (LangGraph)

### Regulation Processing Workflow
```
START → ingest → analyze → detect_changes → generate_maps → assign_departments → human_review → END
```

### Validation Workflow
```
START → extract_evidence → validate_format → ai_validate → score → update_map → END
```

### Escalation Workflow (runs every hour)
```
START → check_overdue → check_high_risk → check_missing_evidence → generate_alerts → notify → END
```

---

## 📊 Risk Calculation Engine

```
Risk Score = Impact × Likelihood × Delay Factor

Impact:    Critical=4, High=3, Medium=2, Low=1
Likelihood: Very Likely=4, Likely=3, Possible=2, Unlikely=1
Delay:     Each day overdue adds +0.1 multiplier

Risk Levels:
  Critical: Score > 30
  High:     Score 20-30
  Medium:   Score 10-19
  Low:      Score < 10
```

---

## 📋 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/regulations/upload` | Upload regulation document |
| GET | `/api/regulations/` | List all regulations |
| GET | `/api/regulations/{id}/analysis` | Get AI analysis |
| GET | `/api/regulations/compare` | Compare two regulations |
| GET | `/api/maps/` | List all MAPs |
| POST | `/api/maps/{id}/approve` | Human approval |
| GET | `/api/departments/{name}/maps` | Dept-specific MAPs |
| POST | `/api/validation/upload` | Upload evidence |
| GET | `/api/audit/report` | Generate audit report |
| GET | `/api/dashboard/metrics` | Dashboard KPIs |

---

## 🏅 Key Differentiators

1. **100% Offline** — No cloud, no API keys, works in air-gapped banking environments
2. **Real Regulatory Data** — Built with actual RBI/SEBI/NPCI content
3. **Explainable AI** — Every AI decision comes with reasoning
4. **Human-in-the-Loop** — Compliance officers approve before assignment
5. **Knowledge Graph** — Visual regulation → MAP → department linkage
6. **Banking-Grade UI** — Enterprise fintech aesthetic

---

## 👥 Team

Built for the **Canara Bank AI Hackathon**  
Theme: Agentic AI for Banking Compliance
