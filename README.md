# Personal Budget Tracker

A simple, self-hosted personal budget tracking application built with FastAPI and React. Track your income and expenses with a clean, modern interface.

## Features

- Track income and expenses
- Categorize transactions
- View financial summary (total income, expenses, balance)
- Clean, responsive UI
- SQLite database for data persistence
- Docker-based deployment for easy setup

## Tech Stack

### Backend
- FastAPI (Python 3.11)
- SQLAlchemy ORM
- SQLite database
- Uvicorn ASGI server

### Frontend
- React 19 with TypeScript
- Vite build tool
- Axios for API calls
- Nginx for production serving

## Quick Start with Docker (Recommended)

### Prerequisites
- Docker and Docker Compose installed
- Ports 3000 and 8000 available

### Start the Application

```bash
# Make the deploy script executable (first time only)
chmod +x deploy.sh

# Start the application
./deploy.sh start

# Or just
./deploy.sh
```

The application will be available at:
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Documentation: http://localhost:8000/docs

### Other Commands

```bash
./deploy.sh stop      # Stop the application
./deploy.sh restart   # Restart the application
./deploy.sh build     # Rebuild Docker images
./deploy.sh logs      # View application logs
./deploy.sh status    # Check service status
./deploy.sh clean     # Remove all containers and images
./deploy.sh help      # Show all available commands
```

## Manual Setup (Without Docker)

### Backend Setup

```bash
# Navigate to backend directory
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the backend server
python main.py
# Or with uvicorn directly:
# uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Backend will be available at http://localhost:8000

### Frontend Setup

```bash
# Navigate to frontend directory
cd frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

Frontend will be available at http://localhost:5173 (Vite default port)

### Production Build (Manual)

```bash
cd frontend
npm run build
# Serve the dist/ folder with any static file server
# Example with Python:
cd dist
python -m http.server 3000
```

## Data Persistence

The SQLite database is stored in the `./data/budget.db` file when using Docker.

To backup your data:
```bash
# Copy the data directory
cp -r data data-backup-$(date +%Y%m%d)
```

To restore from backup:
```bash
# Stop the application
./deploy.sh stop

# Restore the data directory
cp -r data-backup-YYYYMMDD data

# Start the application
./deploy.sh start
```

## API Endpoints

### Transactions
- `POST /transactions` - Create a new transaction
- `GET /transactions` - Get all transactions (with optional filters)
- `GET /transactions/{id}` - Get a specific transaction
- `DELETE /transactions/{id}` - Delete a transaction

### Summary & Metadata
- `GET /summary` - Get financial summary
- `GET /categories` - Get all unique categories
- `GET /health` - Health check endpoint

Full API documentation available at http://localhost:8000/docs when the backend is running.

## Deployment Options

### Option 1: Local Docker (Already Configured)
Use the provided `deploy.sh` script as described above.

### Option 2: VPS Deployment

1. Copy project to your VPS:
```bash
scp -r um-personal-budget user@your-vps-ip:/home/user/
```

2. SSH into your VPS and run:
```bash
cd um-personal-budget
./deploy.sh start
```

3. Configure firewall to allow ports 3000 and 8000, or use a reverse proxy like nginx to serve both on port 80/443.

### Option 3: Fly.io Deployment

For backend:
```bash
cd backend
fly launch
fly deploy
```

For frontend:
```bash
cd frontend
# Update VITE_API_URL in Dockerfile ENV to your backend URL
fly launch
fly deploy
```

### Option 4: Simple VPS with Nginx Reverse Proxy

1. Deploy with Docker on VPS
2. Install nginx on the host
3. Configure nginx to proxy:
   - `/` to `localhost:3000` (frontend)
   - `/api` to `localhost:8000` (backend)
4. Add SSL with Let's Encrypt

Example nginx config:
```nginx
server {
    listen 80;
    server_name yourdomain.com;

    location / {
        proxy_pass http://localhost:3000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }

    location /api {
        proxy_pass http://localhost:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

## Environment Variables

### Backend
- `DATABASE_URL` - SQLite database path (default: `sqlite:///./budget.db`)

### Frontend
- `VITE_API_URL` - Backend API URL (default: `http://localhost:8000`)

To customize, create a `.env` file in the respective directory.

## Development

### Backend Development
```bash
cd backend
source venv/bin/activate
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### Frontend Development
```bash
cd frontend
npm run dev
```

## Project Structure

```
um-personal-budget/
├── backend/
│   ├── main.py              # FastAPI application
│   ├── requirements.txt     # Python dependencies
│   └── Dockerfile           # Backend Docker image
├── frontend/
│   ├── src/
│   │   ├── App.tsx         # Main React component
│   │   ├── App.css         # Styles
│   │   └── index.css       # Global styles
│   ├── package.json        # Node dependencies
│   ├── Dockerfile          # Frontend Docker image (multi-stage)
│   └── nginx.conf          # Nginx configuration
├── docker-compose.yml      # Docker Compose orchestration
├── deploy.sh              # Deployment script
├── .gitignore
└── README.md
```

## Troubleshooting

### Ports Already in Use
If ports 3000 or 8000 are already in use, edit `docker-compose.yml`:
```yaml
ports:
  - "3001:80"   # Change 3000 to 3001 for frontend
  - "8001:8000" # Change 8000 to 8001 for backend
```

### Database Errors
If you encounter database errors, try:
```bash
./deploy.sh stop
rm -rf data/
./deploy.sh start
```

### Docker Build Fails
Clear Docker cache and rebuild:
```bash
./deploy.sh clean
./deploy.sh build
./deploy.sh start
```

## Security Considerations

This is a personal app designed for local or private use. For production deployment:

1. Change CORS settings in `backend/main.py` to restrict allowed origins
2. Add authentication/authorization
3. Use HTTPS with proper SSL certificates
4. Set up proper firewall rules
5. Regular database backups
6. Consider using PostgreSQL instead of SQLite for production

## License

MIT License - Feel free to use this for your personal budgeting needs!

## Contributing

This is a personal project, but feel free to fork and customize for your own use.
