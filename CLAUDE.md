# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Quick Start

### Docker (recommended)
```bash
./deploy.sh start        # Frontend: http://localhost:3000, Backend: http://localhost:8000/docs
./deploy.sh stop         # Stop services
./deploy.sh logs         # Follow logs
./deploy.sh build        # Rebuild images
./deploy.sh status       # Check health
```

### Manual (dev mode)
```bash
# Backend (terminal 1)
cd backend && python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# Frontend (terminal 2)
cd frontend && npm install && npm run dev   # http://localhost:5173
```

### Frontend commands
```bash
npm run dev          # Vite dev server with HMR
npm run build        # Production build to dist/
npm run lint         # ESLint (flat config, typescript-eslint + react-hooks)
npm run preview      # Preview production build
```

### Environment
```bash
# frontend/.env
VITE_API_BASE_URL=http://localhost:8000    # Dev (direct to backend)
VITE_API_BASE_URL=http://localhost:3000/api # Docker (nginx proxy)

# backend (or docker-compose)
DATABASE_URL=sqlite:///./data/budget.db
```

## Architecture

**Stack**: FastAPI (Python) + React 19 (TypeScript/Vite) + SQLite + Tailwind CSS v4

### Backend (`backend/app/`)
- `main.py` — FastAPI app, CORS, router registration, `init_db()` on startup
- `models.py` — SQLAlchemy ORM: Account, Category, Transaction, Budget
- `schemas.py` — Pydantic v2 request/response schemas (Create/Update/Response variants)
- `database.py` — Engine, SessionLocal, `get_db()` dependency
- `routers/` — One file per resource (accounts, categories, transactions, budgets, dashboard, import_csv)

Database tables are auto-created via `Base.metadata.create_all()` (no Alembic migrations yet).

### Frontend (`frontend/src/`)
- `api/` — Axios client (`client.ts`) + per-resource endpoint wrappers
- `components/` — Reusable UI (Layout, Sidebar, StatCard, TransactionTable, TransactionModal, BudgetProgressCard)
- `pages/` — Route components (Dashboard, Transactions, Accounts, Budgets, Categories)
- `types/` — TypeScript interfaces for all API shapes
- `App.tsx` — React Router v7 nested routes, QueryClientProvider

**State**: TanStack React Query v5 for server state (5-min stale time), useState for UI state.

### Data flow
Frontend form → React Query mutation → Axios POST → FastAPI validates (Pydantic) → SQLAlchemy ORM → SQLite. Mutations invalidate query cache → UI re-renders.

### Transaction side effects
Creating/updating/deleting transactions auto-adjusts the associated account balance. Updates revert old balance first, then apply new.

## Key Conventions

### Known issues
- `lucide-react` exports icon types as type-only — always use `import type { LucideIcon }` not `import { LucideIcon }`
- Tailwind CSS v4 uses `@import "tailwindcss"` in index.css and `@tailwindcss/postcss` in postcss.config.js (not the old `tailwindcss` plugin)
- Both `App.js`/`index.js` (old) and `App.tsx`/`main.tsx` (current) exist in src/ — the TSX files are canonical

### Backend patterns
- Routers use `APIRouter(prefix="/resource", tags=["resource"])`
- DB access via `db: Session = Depends(get_db)` dependency injection
- Enums: `AccountType`, `TransactionType`, `CategoryType` (string enums)
- Interactive API docs at `/docs` (Swagger) and `/health` endpoint

### Frontend patterns
- Functional components only, hooks for all state
- File naming: PascalCase components, camelCase API modules
- API response mapping: backend returns snake_case, frontend maps to camelCase in api/ layer
- Barrel exports from `components/index.ts` and `pages/index.ts`

## Project Roadmap

- **Phase 1** (complete): Multi-account CRUD, categories, transactions, budgets, CSV import, dashboard
- **Phase 2** (next): Budget alerts, recurring transactions, savings goals, search/pagination
- **Phase 3**: SimpleFIN bank sync, OFX/QFX import
- **Phase 4**: Analytics, trends, cash flow forecasting, reports

Detailed specs in `specs/` directory: ARCHITECTURE.md, FEATURES.md, ROADMAP.md, USER_STORIES.md.

## Docker topology

| Service | Image | Port | Healthcheck |
|---------|-------|------|-------------|
| backend | python:3.11-slim | 8000 | GET /health |
| frontend | node:20-alpine → nginx:alpine | 3000→80 | wget localhost/ |

Data persisted in `./data/` volume (SQLite DB). Frontend depends_on backend healthy.
