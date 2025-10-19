flowchart LR
  %% ----------- 1. OLTP -----------
  subgraph OLTP["OLTP – Transactions (ACID, haute dispo)"]
    A["PostgreSQL Cluster (Payments, Refunds, Chargebacks)"]
  end

  %% ----------- 2. Intégration -----------
  subgraph PIPE["Intégration & Flux de données"]
    B["Airbyte CDC"]
    C["Kafka – Événements & Temps réel"]
    D["Airflow – Orchestration ETL/ELT"]
  end

  %% ----------- 3. OLAP -----------
  subgraph OLAP["OLAP – Analyse & Reporting"]
    E["Snowflake – Schéma Étoile ou Flocon"]
  end

  %% ----------- 4. NoSQL -----------
  subgraph NOSQL["NoSQL – Données semi/non structurées"]
    F["MongoDB – Logs, JSON, Feedbacks"]
  end

  %% ----------- 5. Sécurité & Monitoring -----------
  subgraph SEC["Sécurité, Conformité & Monitoring"]
    G["Chiffrement, RBAC, Audit – RGPD / PCI-DSS"]
    H["Prometheus + Grafana – Observabilité, Alertes"]
  end

  %% ----------- 6. Scoring Temps réel (facultatif) -----------
  subgraph SCORING["Service Temps Réel (optionnel)"]
    I["API Fraude / Risque – FastAPI, Redis Cache"]
  end

  %% ----------- FLUX PRINCIPAUX -----------
  A -->|CDC| B -->|flux| C
  C -->|batch/stream| D -->|charge & transforme| E
  C -->|logs & interactions| F
  I -->|lecture rapide| F
  I -->|résultats & stats| E
  A & E & F & I -->|métriques| H
  G --> H
