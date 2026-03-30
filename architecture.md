# AI Platform Architecture

## Services

- API Gateway (Port 8000)
- Prompt Service (Port 8001)
- Model Service (Port 8002)
- Agent Service (Port 8003)
- Vector DB Service (Port 8004)

## Flow

User → API Gateway → Agent Service  
Agent Service → Prompt Service  
Agent Service → Model Service  
Model Service → Response + Monitoring  

Optional:
Agent Service → Vector DB Service (for retrieval)

## Notes

- All services are independent
- Communication via REST APIs
- Easily extendable for external systems