# 🚀 Quick Start Guide

## ⚡ 5-Minute Setup

### Prerequisites
- Python 3.11+
- Node.js 18+
- PostgreSQL 15+
- Ollama (https://ollama.com)

### Step 1: Install Ollama & Download Model
```bash
# Install Ollama
curl -fsSL https://ollama.com/install.sh | sh

# Pull the model (choose one)
ollama pull qwen2.5:7b        # Recommended (7B, fastest)
# OR
ollama pull llama3.1:8b       # Alternative
# OR
ollama pull mistral:7b        # Alternative

# Pull embedding model
ollama pull nomic-embed-text

# Start Ollama service
ollama serve &
```

### Step 2: Backend Setup
```bash
cd backend

# Create virtual environment
python3 -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env if needed (defaults work locally)

# Start backend
uvicorn api.main:app --reload --port 8000
```

**Backend will:**
- Auto-create PostgreSQL schema
- Seed demo data (47 regulations, 163 MAPs)
- Start on http://localhost:8000
- Swagger UI: http://localhost:8000/docs

### Step 3: Frontend Setup
```bash
cd frontend

# Install dependencies
npm install

# Create env file
echo "NEXT_PUBLIC_API_URL=http://localhost:8000" > .env.local

# Start development server
npm run dev
```

**Frontend will:**
- Start on http://localhost:3000
- Hot reload enabled

### Step 4: Open Platform
```
http://localhost:3000
```

**Demo Login:**
```
Email:    compliance@canarabank.com
Password: demo123
```

---

## 📊 What You'll See

### Dashboard
- Compliance Readiness: **82%**
- 47 Regulations processed
- 163 MAPs created
- 12 Critical risk items
- Real-time charts and metrics

### Try These Actions
1. **Upload Regulation**
   - Go to Regulations → Upload
   - Drag any PDF (or use samples from `/data/real/`)
   - Watch AI process it in real-time
   
2. **Approve MAPs**
   - Go to MAP Management
   - Click [Approve] on pending MAPs
   - Watch status change to "In Progress"
   
3. **Upload Evidence**
   - Go to Validation Center
   - Upload Excel/PDF files
   - See AI validation results (PASS/FAIL/REVIEW)
   
4. **View Knowledge Graph**
   - Go to Knowledge Graph
   - Click nodes to see relationships
   - Zoom/pan the interactive diagram
   
5. **Generate Audit Report**
   - Go to Audit Center
   - Click [Download PDF]
   - Get compliance readiness report

---

## 🛠️ Useful Commands

### Backend
```bash
# Development with auto-reload
uvicorn api.main:app --reload --port 8000

# Production
gunicorn -w 4 -k uvicorn.workers.UvicornWorker api.main:app

# Database migrations
alembic upgrade head
```

### Frontend
```bash
# Development
npm run dev

# Build for production
npm run build
npm start

# Type checking
npm run lint
```

### Ollama
```bash
# List available models
ollama list

# Pull a model
ollama pull qwen2.5:7b

# Run model interactively
ollama run qwen2.5:7b

# Stop Ollama
killall ollama
```

### Database
```bash
# Connect to PostgreSQL
psql -d canara_compliance -U postgres

# Check tables
\dt

# View regulations
SELECT id, title, authority, risk_level FROM regulations;

# View MAPs
SELECT id, title, owner_department, status FROM maps;
```

### Synthetic Data
```bash
# Generate additional synthetic regulations
python scripts/generate_synthetic_data.py

# Ingest real documents
python scripts/ingest_real_data.py
```

---

## 🔧 Troubleshooting

### Backend won't start
```bash
# Check PostgreSQL is running
psql -c "SELECT version();"

# Check Ollama is running
curl http://localhost:11434/api/tags

# Check ports aren't in use
lsof -i :8000    # Backend
lsof -i :5432    # PostgreSQL
lsof -i :11434   # Ollama
```

### Ollama model not found
```bash
# List downloaded models
ollama list

# Pull missing model
ollama pull qwen2.5:7b

# Check Ollama service
ollama serve &
```

### Database connection error
```bash
# Reset PostgreSQL (dangerous!)
dropdb canara_compliance
createdb canara_compliance

# Then restart backend — it will auto-migrate
```

### Frontend can't reach backend
```bash
# Check backend is running
curl http://localhost:8000/api/health

# Check frontend .env.local has correct URL
cat frontend/.env.local
# Should show: NEXT_PUBLIC_API_URL=http://localhost:8000
```

### AI responses are slow
```bash
# Check Ollama is using GPU
ollama show qwen2.5:7b | grep gpu

# If using CPU, install CUDA/Metal support
# See: https://ollama.com/download

# Alternatively use smaller model
ollama pull mistral:7b  # Faster but less accurate
```

---

## 📁 Project Structure
```
canara-compliance/
├── backend/              # FastAPI + AI agents
│   ├── agents/          # 8 AI agents (ingestion, analysis, etc.)
│   ├── api/             # REST endpoints
│   ├── core/            # Ollama + LangGraph config
│   ├── db/              # SQLAlchemy models
│   ├── services/        # Document processing, risk scoring
│   ├── utils/           # Vector store, PDF generation
│   └── requirements.txt  # Python dependencies
├── frontend/            # Next.js UI
│   ├── src/app/        # Pages (dashboard, regulations, MAPs, etc.)
│   ├── src/components/  # Reusable UI components
│   ├── src/lib/        # API client, utilities
│   └── package.json    # Node dependencies
├── data/
│   ├── real/           # Real RBI/SEBI/NPCI documents
│   └── synthetic/      # Generated test data
├── scripts/            # Setup, data generation, ingestion
├── docs/              # Architecture, API docs
└── docker-compose.yml # Docker deployment
```

---

## 🎓 Learning Resources

- **LangGraph**: https://langchain-ai.github.io/langgraph/
- **FastAPI**: https://fastapi.tiangolo.com/
- **Next.js**: https://nextjs.org/
- **Ollama**: https://ollama.com/
- **ChromaDB**: https://www.trychroma.com/
- **SQLAlchemy**: https://docs.sqlalchemy.org/

---

## ✅ Next Steps

1. ✅ Run the quick start above
2. ✅ Login with demo credentials
3. ✅ Explore the dashboard
4. ✅ Try uploading a regulation
5. ✅ Approve/reject auto-generated MAPs
6. ✅ Upload evidence and see AI validation
7. ✅ View compliance audit report
8. ✅ Customize settings in Settings page

---

## 🎯 Demo Talking Points

**For Business Stakeholders:**
- "This platform automates regulatory obligation extraction, reducing manual review time from days to minutes."
- "Real-time compliance scoring helps board understand regulatory risk exposure at any moment."
- "Escalation alerts ensure no critical regulation deadline is missed."
- "100% offline solution suitable for air-gapped banking environments."

**For Technical Stakeholders:**
- "LangGraph orchestrates 7 AI agents in a directed workflow ensuring quality and traceability."
- "Local Ollama models eliminate API costs and privacy concerns — suitable for regulated industries."
- "PostgreSQL + ChromaDB combo provides both relational data and semantic search capabilities."
- "Explainable AI at every step — every MAP has reasoning attached."

---

**Questions?** See `/docs/architecture.md` or `/DEMO_WALKTHROUGH.md`

Happy demonstrating! 🚀
