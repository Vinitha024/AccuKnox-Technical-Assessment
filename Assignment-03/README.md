# Assignment 03 — Existing project showcase

## Hybrid AI SIEM Platform

The report presents the Hybrid AI SIEM Platform, also known as the Sentrix prototype, as an exploration of security monitoring, machine-learning-based anomaly analysis and AI-assisted security information retrieval.

[Open the project repository](https://github.com/Vinitha024/Hybrid-AI-SIEM-Platform-)

## Complex Python example

The report describes the training entry point as using synthetic security-log records and an Isolation Forest. The sample predictions are a basic sanity check. They are not a statistically valid accuracy estimate, and the report makes no real-world performance claim.

[View train_ml_model.py](https://github.com/Vinitha024/Hybrid-AI-SIEM-Platform-/blob/main/train_ml_model.py)

## Complex database example

The published standalone PostgreSQL incident analytics module provides a six-table relational schema, tenant-scoped foreign keys, JSONB incident metadata, assignment and status history, indexes, a summary view, and historical SQL reports. The report records three passing standalone database tests on PostgreSQL 19.0 using fictional records.

The report explicitly states that the full SIEM API integration is not part of the standalone release. Tenant filtering in the report does not provide database access control. The migration and sample seed are intended for a fresh database.

[View the analytical SQL](https://github.com/Vinitha024/SIEM-Incident-Analytics/blob/0603d1351337e86514193ece569c84b7dcdf0314/database/analytics/incident_analytics.sql)

## Report diagrams

The supplied report includes a PostgreSQL incident data model, a proposed RAG chatbot architecture, and a proposed pgvector retrieval architecture. They are included under [Evidence](../Evidence/README.md).

[Open the complete supplied report](../Evidence/final-assessment-report.docx).
