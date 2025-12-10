# Architectural Overview — Day 1

The Banking Data Platform uses a Lambda-inspired architecture with both
real-time ingestion and batch ingestion paths.

---

## Real-Time Stream Architecture

### Components:
- Event Grid (event notification)
- Azure Function (compute & validation)
- Cosmos DB / Service Bus (processing queue)

### Data Flow:
ATM / UPI logs → Event Grid → Azure Function → Service Bus → Processing layer

---

## Batch Ingestion Architecture

### Components:
- ADLS Gen2 raw zone
- Batch extract files (CSV, JSON)
- PySpark transformation scripts

### Data Flow:
Core banking CSV → ADLS raw → Bronze (cleaned) → Silver (transformed) → Gold

---

## Security & Governance

- vSRX firewall controls VNet traffic
- Private endpoints secure resources
- Azure AD handles authentication
- RBAC roles restrict user access

---

## Monitoring

- Azure Application Insights tracks function executions
- Log Analytics monitors Event Grid, ADLS, and Service Bus
- Dashboard visualises ingestion health

---

## Output of Day 1

1. Architecture documentation  
2. Raw folder structure in ADLS  
3. Event Grid subscription  
4. Service Bus queue/topic  
5. Azure Function skeleton  
6. Network segmentation notes  
