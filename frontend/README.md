# Personal Budget Tracker - Frontend

A simple, functional personal budgeting application built with React, TypeScript, and Tailwind CSS.

## Tech Stack

- React 18 + TypeScript
- Vite
- Tailwind CSS
- React Router DOM
- TanStack Query (React Query)
- Recharts
- Axios
- Lucide React (icons)

## Features

- **Dashboard**: Overview of finances with charts and budget progress
- **Transactions**: Add, edit, delete, and filter transactions
- **Accounts**: Manage bank accounts with different types
- **Budgets**: Set and track monthly/yearly budgets by category
- **Categories**: Organize income and expense categories

## Getting Started

### Prerequisites

- Node.js 18+
- npm or yarn

### Installation

1. Install dependencies:
```bash
npm install
```

2. Create `.env` file:
```bash
cp .env.example .env
```

3. Update the API URL in `.env` if needed:
```
VITE_API_BASE_URL=http://localhost:3000/api
```

### Development

Run the development server:
```bash
npm run dev
```

The app will be available at `http://localhost:5173`

### Build

Build for production:
```bash
npm run build
```

Preview production build:
```bash
npm run preview
```

## Project Structure

```
src/
├── api/           # API client and endpoint functions
├── components/    # Reusable UI components
├── pages/         # Page components for each route
├── types/         # TypeScript type definitions
├── App.tsx        # Main app component with routing
└── main.tsx       # Entry point
```

## API Integration

The frontend expects the backend API to be running at the URL specified in `VITE_API_BASE_URL`.

Expected API endpoints:
- `/api/accounts` - GET, POST, PATCH, DELETE
- `/api/categories` - GET, POST, PATCH, DELETE
- `/api/transactions` - GET, POST, PATCH, DELETE
- `/api/budgets` - GET, POST, PATCH, DELETE
- `/api/budgets/progress` - GET
- `/api/dashboard/stats` - GET
- `/api/dashboard/monthly` - GET

## Notes

- This is a personal use application - keep it simple
- No authentication implemented (add if needed)
- Assumes single currency (USD)
- Default timezone is local browser timezone
