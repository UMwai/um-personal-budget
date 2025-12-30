# Run Tests

Run all tests for the personal budget application.

## Task: $ARGUMENTS

## Backend Tests
```bash
cd /Users/waiyang/Desktop/repo/um-personal-budget/backend
pytest tests/ -v
```

## Frontend Tests
```bash
cd /Users/waiyang/Desktop/repo/um-personal-budget/frontend
npm test
```

## Test Categories
- **Unit Tests**: Model logic, calculations
- **API Tests**: Endpoint validation
- **Component Tests**: React component rendering

## Coverage
```bash
cd /Users/waiyang/Desktop/repo/um-personal-budget/backend
pytest --cov=app tests/
```

## Example Usage
- `/run-tests` - All tests
- `/run-tests backend` - Backend only
- `/run-tests frontend` - Frontend only
- `/run-tests --coverage` - With coverage report
