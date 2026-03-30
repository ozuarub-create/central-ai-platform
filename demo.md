# Demo Steps

## 1. Start all services

- api-gateway (8000)
- prompt-service (8001)
- model-service (8002)
- agent-service (8003)
- vector-db-service (8004)

## 2. Create a prompt

POST /prompts

## 3. Run agent

GET /run-agent/greeting

## 4. Show monitoring

POST /generate → shows token usage and cost

## 5. Vector search

POST /add  
POST /search

## Result

Single AI platform handling multiple capabilities via shared services