# Network & Firewall Configuration (Day 1)

## Objective
Secure the data ingestion layer by isolating services inside a controlled VNet and enforcing firewall rules using Juniper vSRX.

---

## 1. VNet Setup
- Create an Azure Virtual Network with separate subnets:
  - `ingestion-subnet`
  - `processing-subnet`
  - `db-subnet`
- Enable subnet delegation where needed (e.g., for Azure Functions or Synapse).

---

## 2. Juniper vSRX Firewall
The Juniper vSRX virtual firewall is placed between ingestion components and downstream systems.

### Responsibilities:
- Enforce network segmentation
- Control traffic between:
  - Storage → Function
  - Function → Service Bus
  - Service Bus → Processing layers
- IP filtering and threat protection

---

## 3. Required Firewall Rules

### 🔹 Allow these flows:
| Source | Destination | Port | Use-case |
|--------|-------------|------|----------|
| Event Grid | Azure Function | 443 | Trigger events |
| Function App | Service Bus | 443 | Push messages |
| ADLS | Synapse / Databricks | 443 | Read & write data |
| Admin IP | Firewall | 22 / 443 | Management |

### 🔹 Deny:
- Any inbound traffic from public networks  
- Cross-subnet communication not defined in architecture  

---

## 4. Private Endpoints
Enable private endpoints for:
- ADLS Gen2
- Service Bus
- Key Vault
- Azure SQL DB

This ensures traffic stays inside the VNet.

---

## 5. Logging & Monitoring
- Enable NSG Flow Logs → Log Analytics
- vSRX telemetry → Application Insights / SIEM tools
