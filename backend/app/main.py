from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import init_db
from app.routers import accounts, categories, transactions, budgets, dashboard, import_csv

app = FastAPI(title="Personal Budget API", version="1.0.0")

# CORS - allow all origins for personal use
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize database
@app.on_event("startup")
def on_startup():
    init_db()

# Include routers
app.include_router(accounts.router)
app.include_router(categories.router)
app.include_router(transactions.router)
app.include_router(budgets.router)
app.include_router(dashboard.router)
app.include_router(import_csv.router)

@app.get("/")
def root():
    return {"message": "Personal Budget API", "version": "1.0.0"}

@app.get("/health")
def health():
    return {"status": "healthy"}
