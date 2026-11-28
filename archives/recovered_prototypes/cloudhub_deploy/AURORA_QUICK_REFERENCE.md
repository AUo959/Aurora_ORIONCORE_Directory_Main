# ⚡ Aurora CloudBank Symbolic - Quick Reference Card

**Version:** 2.1.0 | **Status:** ✅ Production-Ready | **Updated:** November 18, 2025

---

## 🎯 Essential Information

| Item | Value |
|------|-------|
| **Repository** | https://github.com/AUo959/aurora-cloudbank-symbolic.git |
| **Live Demo** | https://auo959.github.io/aurora-cloudbank-symbolic |
| **Local Path** | `~/Library/Mobile Documents/.../Aurora_ORIONCORE_Directory_Main/Aurora_Sim_Architecture/aurora-cloudbank-symbolic-main/` |
| **Status** | ✅ Fully Operational, 0 HIGH vulnerabilities, 100% tests passing |

---

## 🚀 Quick Start (3 Commands)

```bash
make setup      # Bootstrap environment (installs dependencies, sets up venv)
make check      # Validate everything works (runs lint + tests)
make run        # Launch the platform (OR: python api/aurora_api.py)
```

**Access Points:**
- API: http://localhost:8000
- Docs: http://localhost:8000/docs
- Health: http://localhost:8000/health
- Metrics: http://localhost:8000/metrics

---

## 📊 System Architecture (10-Second Overview)

```
API Gateway (50+ endpoints)
    ↓
├─ Quantum Simulator (AWS/Azure/IBM/Google)
├─ AuMemManager (56K memory capacity)
├─ AI Interface (Claude/GPT multi-model)
├─ R-2 Telemetry (Prometheus/Grafana)
├─ Ethics Monitor (drift detection)
└─ Synergy Dashboard (component intelligence)
```

**Core Stats:**
- 48,347 lines Python code
- 50+ REST API endpoints
- 100% test coverage (1065 tests)
- 0 HIGH security vulnerabilities
- 319 documentation files

---

## 🔧 Essential Commands

### Development
```bash
python api/aurora_api.py              # Start API server
./launch-demo.sh                      # Launch demo
python scripts/dev-status.py          # System diagnostics
```

### Testing
```bash
make test                             # Full test suite
pytest -m unit                        # Unit tests only
pytest -m integration                 # Integration tests
make test-coverage                    # Coverage report
```

### Code Quality
```bash
make lint                             # Lint code (CI scope)
make check                            # Lint + test
make security                         # Security scans
```

### Deployment
```bash
./aurora_optimal_workflow.sh start    # Full deployment workflow
docker-compose up -d                  # Docker stack
kubectl apply -f k8s/                # Kubernetes
vercel --prod                        # Serverless
```

### Monitoring
```bash
./scripts/start_continuous_monitoring.sh
python scripts/aurora_maintenance.py
./scripts/deployment_status_summary.sh
```

### Git Operations
```bash
python scripts/gitwiz.py              # Git automation
./scripts/cleanup_stale_branches.sh   # Branch cleanup
```

---

## 🧩 Core Components

| Component | Purpose | Endpoints | Docs |
|-----------|---------|-----------|------|
| **AuMemManager** | Quantum memory (56K) | 11 | AUMEMMANAGER_ANALYSIS.md |
| **Quantum Sim** | Quantum computing | 13 | QUANTUM_CLOUD_BACKENDS.md |
| **AI Core** | Multi-model routing | 8 | AI_FEATURES.md |
| **R-2 Telemetry** | Observability | 8 | R2_AGENT_TELEMETRY.md |
| **Ethics Monitor** | Drift detection | 14 | IMPLEMENTATION_SUMMARY_MONITORING.md |
| **Synergy** | Component intelligence | 6 | SYNERGY_DASHBOARD_IMPLEMENTATION.md |

---

## 🔑 Key Configuration

### Environment Variables (.env)
```bash
# Essential
AURORA_SECRET_KEY=changeme
AURORA_API_URL=http://localhost:8080
COMMAND_NODE_PORT=3001
AES_KEY_256_HEX=your_64_char_hex_key  # openssl rand -hex 32

# AI Models (Optional)
CLAUDE_API_KEY=sk-ant-...
OPENAI_API_KEY=sk-...

# Quantum Backends (Optional)
AWS_BRAKET_ROLE_ARN=arn:aws:iam::...
AZURE_QUANTUM_WORKSPACE=your_workspace
IBM_QUANTUM_TOKEN=your_token

# Monitoring (Optional)
PROMETHEUS_ENDPOINT=http://prometheus:9090
GRAFANA_ENDPOINT=http://grafana:3000
```

---

## 📁 Critical Files

| File | Purpose |
|------|---------|
| `README.md` | Main documentation |
| `CHANGELOG.md` | Version history |
| `Makefile` | Build automation |
| `.env.example` | Environment template |
| `requirements.txt` | Python dependencies |
| `docker-compose.yml` | Container orchestration |
| `T71_FINAL_EXPORT_MANIFEST.json` | Latest export state |
| `fleet_manifest.json` | Fleet registry |

**Key Directories:**
- `api/` - FastAPI server
- `modules/` - Core functionality (302 files)
- `src/` - Implementation layer
- `tests/` - Test suite (109 files)
- `docs/` - Documentation (319 files)
- `scripts/` - Automation (40+ scripts)
- `config/` - Configuration files
- `operations/` - Operational configs

---

## 🛸 Fleet Status

| Craft | Type | Status | Location |
|-------|------|--------|----------|
| Aurora Prime | Command | ✅ Operational | Bay 1 |
| Liora Explorer | Research | ✅ Operational | Bay 2 |
| Archy Architect | Construction | ✅ Operational | Bay 3 |
| Probe Alpha | Survey | ✅ Deployed | Sector 7 |
| Probe Beta | Quantum | ✅ Standby | Launch Tube 1 |
| Drone Swarm Gamma | Maintenance | ✅ Operational | Drone Bay |
| Scout Delta | Recon | ⚠️ Maintenance | Repair Bay |

**Overall Fleet Status:** GREEN (6/7 operational)

---

## 📡 API Quick Reference

### Memory (AuMemManager)
```bash
POST   /aumem/memory/create      # Create memory
POST   /aumem/retrieve           # Semantic search
GET    /aumem/metrics            # System health
```

### Quantum Computing
```bash
POST   /quantum/simulate         # Run circuit
POST   /quantum/scenarios        # Execute scenario
GET    /quantum/backends         # List backends
```

### AI Interface
```bash
POST   /ai/execute               # Execute with auto-selection
GET    /ai/available-models      # List models
GET    /ai/token-usage           # Usage stats
```

### Telemetry
```bash
POST   /api/telemetry/track      # Track operation
GET    /api/telemetry/metrics/{agent_id}  # Get metrics
GET    /api/telemetry/anomalies  # List anomalies
```

### Monitoring & Ethics
```bash
POST   /api/monitoring/baseline  # Establish baseline
POST   /api/monitoring/check-drift  # Check drift
POST   /api/ethics/evaluate      # Ethics check
GET    /api/monitoring/dashboard # Dashboard data
```

---

## 🔐 Security Quick Check

```bash
# Run security scan
./scripts/security_audit.sh

# Check vulnerabilities
make security

# Apply fixes
./scripts/apply_security_fixes.sh
```

**Current Status:**
- HIGH vulnerabilities: 0
- Security protocols: L3-L5 enforced
- Audit logging: Active
- Ethics monitoring: Active

---

## 🐛 Troubleshooting (Top 5 Issues)

### 1. Import Errors
```bash
make setup  # Reinstall dependencies
```

### 2. Port Already in Use
```bash
lsof -ti:8000 | xargs kill -9  # Kill process on port 8000
```

### 3. API Key Errors
```bash
# Verify keys are set
echo $CLAUDE_API_KEY
echo $OPENAI_API_KEY

# Set if missing
export CLAUDE_API_KEY=sk-ant-...
```

### 4. Test Failures
```bash
pytest -v --tb=short  # Verbose output with short traceback
```

### 5. Git Conflicts
```bash
python scripts/gitwiz.py  # Use GITWiz for resolution
```

---

## 📚 Documentation Index

**Essential Docs:**
- Main: `README.md`
- Current Status: `docs/operational/status/CURRENT_STATUS_SUMMARY.md`
- Workflow Guide: `docs/operational/guides/AURORA_OPTIMAL_WORKFLOW_GUIDE.md`
- Deployment: `docs/operational/guides/DEPLOYMENT_READY.md`

**Component Docs:**
- Memory: `docs/operational/reports/AUMEMMANAGER_ANALYSIS.md`
- Quantum: `docs/QUANTUM_CLOUD_BACKENDS.md`
- AI: `docs/AI_FEATURES.md`
- Telemetry: `docs/R2_AGENT_TELEMETRY.md`
- Monitoring: `IMPLEMENTATION_SUMMARY_MONITORING.md`

**Full Index:** `docs/index.md`

---

## 🎯 Common Workflows

### New Feature Development
```bash
git checkout -b feature/new-capability
# ... develop ...
python scripts/gitwiz.py merge feature/new-capability
```

### Deploy to Production
```bash
./aurora_optimal_workflow.sh start  # Complete deployment
# OR specific phase:
./aurora_optimal_workflow.sh start deploy
```

### Run Tests Before Commit
```bash
make check  # Lint + test
```

### Monitor System Health
```bash
./scripts/start_continuous_monitoring.sh
```

### Maintenance
```bash
python scripts/aurora_maintenance.py
./scripts/cleanup_stale_branches.sh
```

---

## 📞 Support & Resources

| Resource | Link |
|----------|------|
| **GitHub** | https://github.com/AUo959/aurora-cloudbank-symbolic |
| **Issues** | https://github.com/AUo959/aurora-cloudbank-symbolic/issues |
| **Discussions** | https://github.com/AUo959/aurora-cloudbank-symbolic/discussions |
| **Live Demo** | https://auo959.github.io/aurora-cloudbank-symbolic |

**Documentation:**
- README: `README.md`
- Comprehensive Reference: `AURORA_COMPREHENSIVE_REFERENCE.md`
- This Quick Reference: `AURORA_QUICK_REFERENCE.md`

---

## ⚡ One-Liners

```bash
# Complete setup and launch in one command
make setup && make check && make run

# Quick health check
curl http://localhost:8000/health

# System status with diagnostics
python scripts/dev-status.py

# Deploy everything
./aurora_optimal_workflow.sh start

# Clean and rebuild
make setup && docker-compose up --build -d

# Run all tests with coverage
make test-coverage

# Security audit
make security

# Git automation
python scripts/gitwiz.py
```

---

**🌟 Aurora CloudBank Symbolic - Production-Ready Quantum-Symbolic Computing Platform 🌟**

**Status:** ✅ FULLY OPERATIONAL | **Last Updated:** November 18, 2025
