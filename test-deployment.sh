#!/bin/bash

# Test script to verify deployment is working correctly
# Usage: ./test-deployment.sh

set -e

GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
NC='\033[0m'

echo "=== Personal Budget App - Deployment Test ==="
echo

# Test 1: Check if containers are running
echo -n "Test 1: Checking if containers are running... "
if docker ps | grep -q "budget-backend" && docker ps | grep -q "budget-frontend"; then
    echo -e "${GREEN}PASS${NC}"
else
    echo -e "${RED}FAIL${NC}"
    echo "Containers are not running. Run './deploy.sh start' first."
    exit 1
fi

# Test 2: Check backend health endpoint
echo -n "Test 2: Checking backend health endpoint... "
if curl -s http://localhost:8000/health | grep -q "healthy"; then
    echo -e "${GREEN}PASS${NC}"
else
    echo -e "${RED}FAIL${NC}"
    echo "Backend health check failed"
    exit 1
fi

# Test 3: Check backend API docs
echo -n "Test 3: Checking backend API docs... "
if curl -s http://localhost:8000/docs | grep -q "FastAPI"; then
    echo -e "${GREEN}PASS${NC}"
else
    echo -e "${RED}FAIL${NC}"
    echo "API docs not accessible"
    exit 1
fi

# Test 4: Check frontend is serving
echo -n "Test 4: Checking frontend is serving... "
if curl -s http://localhost:3000 | grep -q "Personal Budget"; then
    echo -e "${GREEN}PASS${NC}"
else
    echo -e "${RED}FAIL${NC}"
    echo "Frontend not accessible"
    exit 1
fi

# Test 5: Test creating a transaction
echo -n "Test 5: Testing transaction creation... "
RESPONSE=$(curl -s -X POST http://localhost:8000/transactions \
  -H "Content-Type: application/json" \
  -d '{
    "description": "Test Transaction",
    "amount": 100.00,
    "category": "Test",
    "transaction_type": "income",
    "transaction_date": "2025-01-01"
  }')

if echo "$RESPONSE" | grep -q "Test Transaction"; then
    echo -e "${GREEN}PASS${NC}"
    # Get the transaction ID and clean it up
    TRANSACTION_ID=$(echo "$RESPONSE" | grep -o '"id":[0-9]*' | grep -o '[0-9]*')
    if [ ! -z "$TRANSACTION_ID" ]; then
        curl -s -X DELETE http://localhost:8000/transactions/$TRANSACTION_ID > /dev/null
    fi
else
    echo -e "${RED}FAIL${NC}"
    echo "Transaction creation failed"
    exit 1
fi

# Test 6: Test getting summary
echo -n "Test 6: Testing summary endpoint... "
if curl -s http://localhost:8000/summary | grep -q "total_income"; then
    echo -e "${GREEN}PASS${NC}"
else
    echo -e "${RED}FAIL${NC}"
    echo "Summary endpoint failed"
    exit 1
fi

# Test 7: Check data persistence (database file exists)
echo -n "Test 7: Checking database persistence... "
if [ -f "./data/budget.db" ]; then
    echo -e "${GREEN}PASS${NC}"
else
    echo -e "${YELLOW}WARNING${NC}"
    echo "Database file not found. It will be created on first transaction."
fi

echo
echo "=== All tests passed! ==="
echo
echo "Your Personal Budget App is running correctly!"
echo
echo "Access points:"
echo "  Frontend: http://localhost:3000"
echo "  Backend API: http://localhost:8000"
echo "  API Docs: http://localhost:8000/docs"
echo
