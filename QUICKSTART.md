# Quick Start Guide

Get your Personal Budget Tracker running in 2 minutes.

## Prerequisites

- Docker and Docker Compose installed
- Ports 3000 and 8000 available

Don't have Docker? [Install it here](https://docs.docker.com/get-docker/)

## Start the App

```bash
# Clone or navigate to the project
cd um-personal-budget

# Start everything
./deploy.sh start
```

That's it! Wait 1-2 minutes for the build to complete.

## Access the App

- **Frontend:** http://localhost:3000
- **Backend API:** http://localhost:8000
- **API Docs:** http://localhost:8000/docs

## First Time Usage

1. Open http://localhost:3000
2. Fill in the "Add Transaction" form:
   - Description: "January Salary"
   - Amount: 5000
   - Category: "Salary"
   - Type: Income
   - Date: Today's date
3. Click "Add Transaction"
4. Watch your balance update

## Common Commands

```bash
./deploy.sh start    # Start the app
./deploy.sh stop     # Stop the app
./deploy.sh logs     # View logs
./deploy.sh restart  # Restart everything
./deploy.sh status   # Check service status
```

## Test Everything Works

```bash
./test-deployment.sh
```

This runs automated tests to verify all endpoints are working.

## Stop the App

```bash
./deploy.sh stop
```

Your data is saved in `./data/budget.db` and will persist between restarts.

## Troubleshooting

### Port Already in Use

Edit `docker-compose.yml` and change the ports:
```yaml
ports:
  - "3001:80"   # Changed from 3000
  - "8001:8000" # Changed from 8000
```

### Can't Connect to Backend

Check if backend is running:
```bash
docker logs budget-backend
```

### Fresh Start

If something is broken, clean everything and restart:
```bash
./deploy.sh clean
./deploy.sh start
```

## Next Steps

- Read [README.md](README.md) for full documentation
- Read [DEPLOYMENT.md](DEPLOYMENT.md) for production deployment options
- Check your data in `./data/budget.db`
- Backup your data regularly: `cp -r data data-backup`

## Need Help?

1. Check logs: `./deploy.sh logs`
2. Check Docker: `docker ps`
3. View backend logs: `docker logs budget-backend`
4. View frontend logs: `docker logs budget-frontend`

---

Made with FastAPI + React. Simple, self-hosted, yours to keep.
