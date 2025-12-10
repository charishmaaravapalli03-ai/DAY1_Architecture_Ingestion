# DAY 1 — Architecture & Data Ingestion Layer

## 1. Architectural Overview
This module sets up the foundation of the Azure Banking Data Platform using a
Lambda-style architecture that supports both real-time ingestion and batch ingestion.

### Architecture Components

| Component | Function | Data Flow Example |
|----------|----------|-------------------|
| **Real-Time Stream** | Event-driven ingestion | ATM/UPI logs → Event Grid → Azure Function → Cosmos DB |
| **Batch Ingestion** | Bulk data handling | Core banking batch files → ADLS |
| **Master Data Store** | Reference data | Customer master → Azure SQL DB |
| **ETL & Transformation** | Data processing | PySpark ETL → Synapse / Azure SQL DWH |
| **Security** | Network segmentation | Juniper vSRX firewall |
| **Monitoring** | Observability | Application Insights + Log Analytics |
| **Automation** | Deployment pipeline | CI/CD (GitHub Actions / Azure DevOps) |

---

## 2. Source Systems Definition

### A. Real-Time Streams (Event Driven)
- ATM withdrawal logs  
- UPI debit/credit events  
- Mobile banking login events  

### B. Batch Systems (Scheduled/Ad-hoc)
- Daily core banking extracted CSVs  
- Account master updates  
- KYC documents  

---

## 3. Setup & Deliverables

### ✔ ADLS Gen2 Containers

### ✔ Event Grid Setup
- Enable Event Grid subscription on Blob Storage  
- Trigger → Azure Function  

### ✔ Service Bus Setup
- Create ingestion queue/topic  
- Used for real-time orchestration  

### ✔ Build Python Azure Function
- Event Grid Trigger → Validate file metadata  
- Push ingestion request → Storage Queue / Service Bus  

### ✔ Network Setup
- Deploy Juniper vSRX firewall  
- Secure VNet-to-service communication  

---

## 4. Deliverables for Day-1 Git Repo
- High-level architecture (PNG / diagram)  
- ADLS container folder structure (empty folders included)  
- Event Grid setup documentation  
- Service Bus setup documentation  
- Sample Python Function (Event Trigger)  
- Network notes (firewall/VNet)  

---

## 5. Status Checklist
| Task | Status |
|------|--------|
| ADLS containers created | ☐ |
| Event Grid configured | ☐ |
| Service Bus queue/topic created | ☐ |
| Python ingestion function created | ☐ |
| Network segmentation completed | ☐ |
