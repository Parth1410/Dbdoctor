# DBDoctor
### AI-Powered PostgreSQL Performance Monitoring, Diagnosis and Optimization Platform

![Python](https://img.shields.io/badge/Python-3.12%2B-blue)
![PostgreSQL](https://img.shields.io/badge/Database-PostgreSQL-336791)
![FastAPI](https://img.shields.io/badge/Backend-FastAPI-009688)
![React](https://img.shields.io/badge/Frontend-React%20%2B%20TypeScript-61DAFB)
![Machine Learning](https://img.shields.io/badge/ML-scikit--learn-orange)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-In%20Development-yellow)

**DBDoctor is a local-first, AI-assisted PostgreSQL database observability and performance diagnosis platform that monitors database activity, identifies inefficient SQL queries, analyses execution plans, detects performance anomalies, evaluates index usage and generates evidence-based optimization recommendations.**

The platform combines traditional database monitoring, SQL performance analysis, rule-based diagnostics and machine learning to help developers understand why their databases are experiencing performance problems and how those problems can be investigated and resolved.

Unlike conventional database dashboards that primarily display metrics, DBDoctor aims to interpret database behaviour and translate technical findings into actionable recommendations.

---

# 1. Project Overview

Modern applications depend heavily on databases to store, retrieve and process large volumes of information. As application usage grows, database performance can become a significant bottleneck.

Common problems include:

- Slow SQL queries and inefficient query execution plans.
- Missing or unsuitable database indexes.
- Excessive sequential table scans.
- High database connection utilisation.
- Long-running queries and transactions.
- Lock contention and blocked database operations.
- Inefficient joins and filtering operations.
- Increased disk reads and temporary data usage.
- Unexpected changes in query execution time.
- Database performance degradation after application updates.

Identifying these problems manually requires knowledge of SQL, database internals, query execution plans, indexing, transaction management and database monitoring.

DBDoctor aims to simplify this investigation process by continuously collecting PostgreSQL performance statistics, analysing query behaviour, identifying potential bottlenecks and providing recommendations through an interactive monitoring dashboard.

The platform also incorporates machine learning to identify unusual performance patterns and uses an evidence-based diagnosis engine to explain detected problems.

## 1.1 Problem Statement

Developers often discover database performance problems only after application response times increase or users begin experiencing failures.

Although PostgreSQL provides extensive monitoring facilities, interpreting its statistics and execution plans requires technical expertise.

DBDoctor addresses this problem by providing a unified platform that:

1. Collects database performance information.
2. Identifies potentially inefficient SQL queries.
3. Examines query execution plans.
4. Analyses database index utilisation.
5. Monitors active connections and locking behaviour.
6. Detects unusual query performance patterns.
7. Generates diagnostic explanations.
8. Recommends possible database optimisations.
9. Tracks performance changes over time.
10. Measures the impact of optimisations through controlled benchmarks.

## 1.2 Primary Objective

The primary objective is to develop a reusable PostgreSQL monitoring and diagnosis tool that can connect to a PostgreSQL database, analyse its operational behaviour and provide developers with understandable, evidence-backed performance insights.

## 1.3 Project Philosophy

DBDoctor follows five core principles:

- **Observability first:** Collect actual database statistics instead of relying on fabricated monitoring data.
- **Evidence-based diagnosis:** Every recommendation should be supported by query statistics, database metadata or execution-plan information.
- **Automation with human approval:** The system recommends optimisations but does not automatically modify production databases.
- **Local-first development:** Core functionality operates entirely on the local machine without requiring paid cloud services or commercial APIs.
- **Performance awareness:** Monitoring overhead should be controlled so that the monitoring system does not become another database bottleneck.

---

# 2. Key Features

The project is divided into multiple functional modules.

## 2.1 PostgreSQL Database Monitoring

DBDoctor connects to a PostgreSQL database using a dedicated monitoring account and retrieves database activity and performance statistics.

The monitoring engine will collect:

- Database connection information.
- Active and idle connections.
- Long-running queries.
- Database-level statistics.
- Table access statistics.
- Index usage statistics.
- Query execution statistics.
- Database block reads and cache hits.
- Transaction and deadlock statistics.
- Locking and blocking information.

**Primary PostgreSQL monitoring views:**

| PostgreSQL View | Purpose |
|---|---|
| `pg_stat_activity` | Monitor active database connections and running queries |
| `pg_stat_statements` | Collect aggregated SQL execution statistics |
| `pg_stat_database` | Monitor database-level activity |
| `pg_stat_user_tables` | Analyse table access patterns and sequential scans |
| `pg_stat_user_indexes` | Examine index utilisation |
| `pg_locks` | Identify active locks and lock contention |
| `pg_stat_all_tables` | Inspect table statistics |
| `pg_statio_user_tables` | Monitor table-level block access statistics |

Monitoring will be performed at configurable intervals, with historical snapshots stored in the DBDoctor metadata database.

## 2.2 Slow Query Detection

The slow query detection engine identifies SQL queries that exhibit potentially inefficient performance.

It will analyse:

- Average execution time.
- Maximum execution time.
- Standard deviation of execution time.
- Total execution time.
- Number of executions.
- Rows returned.
- Shared buffer reads and hits.
- Temporary block reads.
- Changes in execution performance over time.

Queries will be classified according to configurable performance thresholds and their observed behaviour.

Example:

| Query | Average execution time | Classification |
|---|---:|---|
| User lookup | 12 ms | Healthy |
| Candidate search | 1,800 ms | Critical |
| Job applications | 650 ms | Warning |
| Interview schedule | 35 ms | Healthy |

These thresholds will be configurable rather than treated as universal performance standards.

DBDoctor will rank queries using both individual execution characteristics and cumulative resource consumption.

## 2.3 Query Execution Plan Analysis

DBDoctor will inspect PostgreSQL query execution plans to identify potentially inefficient database operations.

It will use PostgreSQL's `EXPLAIN` command and structured JSON execution plans.

The analysis engine will examine:

- Sequential scans.
- Index scans.
- Index-only scans.
- Bitmap heap scans.
- Nested loop joins.
- Hash joins.
- Merge joins.
- Sort operations.
- Disk-based sorts.
- Estimated versus actual row counts.
- Execution time.
- Planning time.
- Buffer utilisation.

Example SQL:

```sql
EXPLAIN (FORMAT JSON)
SELECT *
FROM candidates
WHERE email = 'example@gmail.com';
```

The query plan will be collected and interpreted by the backend analysis engine.

The system will attempt to identify:

- Unnecessary large-table sequential scans.
- Inefficient join strategies.
- Missing or unsuitable indexes.
- Significant cardinality-estimation errors.
- Expensive sorting operations.
- Excessive temporary block usage.

`EXPLAIN ANALYZE` will be supported as an explicitly controlled benchmarking operation. It will not be automatically executed against arbitrary production queries.

## 2.4 Index Usage Analysis and Index Advisor

The Index Advisor will examine existing indexes and query access patterns to identify potential indexing improvements.

It will consider:

- Frequently filtered columns.
- Existing indexes.
- Index scans and sequential scans.
- Index selectivity.
- Column cardinality.
- Composite filtering conditions.
- Index usage statistics.
- Table size and query execution behaviour.

Potential recommendations include:

- Creating a B-tree index.
- Evaluating a composite index.
- Evaluating a partial index.
- Investigating unused indexes.
- Reviewing redundant indexes.
- Reordering composite index columns where appropriate.

Example:

Problematic query:

```sql
SELECT *
FROM applications
WHERE job_id = 101
AND status = 'SHORTLISTED';
```

Potential recommendation:

```sql
CREATE INDEX idx_applications_job_status
ON applications(job_id, status);
```

The Index Advisor will provide the reasoning behind its recommendations.

It will also support before-and-after benchmarking to evaluate whether the proposed index actually improves performance.

A sequential scan will not automatically be classified as a problem because PostgreSQL may correctly choose one for small tables or queries that retrieve a substantial proportion of records.

**Important:** Index recommendations will remain advisory. DBDoctor will not automatically create or remove production indexes.

## 2.5 Database Connection Monitoring

This module will monitor PostgreSQL connection behaviour.

It will display:

- Maximum permitted connections.
- Active connections.
- Idle connections.
- Idle-in-transaction connections.
- Connection utilisation percentage.
- Connection pool utilisation where application-level pool metrics are available.
- Long-running transactions.
- Connection-related warnings.

Example:

```text
Maximum Connections: 100
Active Connections: 65
Idle Connections: 22
Connection Utilisation: 87%
Status: High Utilisation
```

The system will identify unusually high connection usage and recommend investigating connection pooling, long-running transactions and application connection management.

## 2.6 Lock and Transaction Monitoring

DBDoctor will inspect PostgreSQL locking information to identify potential transaction-related performance problems.

The module will analyse:

- Active locks.
- Waiting locks.
- Blocking processes.
- Blocked queries.
- Long-running transactions.
- Deadlock statistics.

The system will use `pg_locks`, `pg_stat_activity` and PostgreSQL blocking-process information.

It will help developers understand which transactions are waiting and which processes may be responsible for the blockage.

## 2.7 AI-Assisted Database Diagnosis

This is one of the central components of DBDoctor.

The diagnosis engine will combine deterministic database rules, historical metrics and machine learning predictions.

It will generate understandable explanations for identified performance problems.

Example:

**Detected issue:** Inefficient candidate search.

**Observed evidence:**
- Execution time: 920 ms.
- Scan type: Sequential Scan.
- Rows examined: 2,000,000.
- Rows returned: 5.
- Existing index: Not detected on the relevant filter column.

**Possible diagnosis:**

The query examines a large number of candidate records while returning very few results. An appropriate index on the filtering column may reduce the amount of data examined.

**Suggested investigation:**
1. Inspect the relevant filtering conditions.
2. Review existing indexes.
3. Check column selectivity.
4. Evaluate a suitable index.
5. Compare execution plans before and after optimisation.

The diagnosis engine will distinguish measured facts from hypotheses and avoid guaranteeing performance improvements without testing.

## 2.8 Machine Learning-Based Anomaly Detection

DBDoctor will incorporate machine learning to identify unusual changes in database performance.

The initial anomaly detection implementation will use the Isolation Forest algorithm from scikit-learn.

The model will examine features such as:

- Average query execution time.
- Query call frequency.
- Total query execution time.
- Rows returned per execution.
- Shared block reads.
- Temporary block reads.
- Connection utilisation.
- Database activity patterns.

The anomaly detection engine will establish performance baselines and identify observations that significantly deviate from expected behaviour.

Example:

```text
Query: Candidate Search

Historical Average: 75 ms
Current Average: 920 ms

Performance Change: Significant increase

Anomaly Status: Detected
```

The model will initially operate as a supplementary detection mechanism. Rule-based checks will remain available during the initial data collection and baseline-building period.

## 2.9 Historical Performance Tracking

DBDoctor will retain historical monitoring snapshots to identify performance changes over time.

The dashboard will display:

- Query execution trends.
- Slow query frequency.
- Database connection utilisation.
- Index usage patterns.
- Database activity trends.
- Detected anomalies.
- Open and resolved alerts.
- Before-and-after optimisation results.

The system will also account for PostgreSQL statistics resets and disappearing query-statistics entries when calculating interval-based metrics.

---

# 3. System Architecture

DBDoctor follows a modular architecture consisting of a frontend dashboard, backend API, PostgreSQL monitoring engine, analysis services, machine learning module and metadata storage layer.

## 3.1 High-Level Architecture

```mermaid
flowchart TB
    USER["Developer / Database Administrator"]

    subgraph FRONTEND["Frontend Layer"]
        UI["React + TypeScript Dashboard"]
        CHARTS["Performance Charts and Query Explorer"]
        UI --> CHARTS
    end

    subgraph BACKEND["Backend Layer - FastAPI"]
        API["REST API"]
        COLLECTOR["Monitoring and Collection Service"]
        ANALYSER["Query Analysis Engine"]
        PLAN["Execution Plan Parser"]
        INDEX["Index Advisor"]
        LOCK["Connection and Lock Analyzer"]
        ALERT["Alert Management"]
    end

    subgraph DATABASE["Monitored PostgreSQL Database"]
        ACTIVITY["pg_stat_activity"]
        STATEMENTS["pg_stat_statements"]
        TABLES["Table and Index Statistics"]
        LOCKS["pg_locks"]
        PLANS["EXPLAIN Plans"]
    end

    subgraph INTELLIGENCE["Intelligence Layer"]
        RULES["Rule-Based Diagnosis"]
        ML["Isolation Forest"]
        AI["Diagnostic Explanation Engine"]
    end

    subgraph STORAGE["DBDoctor Internal Storage"]
        META["Metadata PostgreSQL Database"]
        SNAP["Metric Snapshots"]
        HISTORY["Query and Plan History"]
        DIAG["Alerts and Diagnoses"]
    end

    USER --> UI
    UI --> API
    API --> COLLECTOR
    COLLECTOR --> ACTIVITY
    COLLECTOR --> STATEMENTS
    COLLECTOR --> TABLES
    COLLECTOR --> LOCKS
    COLLECTOR --> PLANS

    COLLECTOR --> META
    META --> SNAP
    META --> HISTORY
    META --> DIAG

    COLLECTOR --> ANALYSER
    ANALYSER --> PLAN
    ANALYSER --> INDEX
    ANALYSER --> LOCK

    ANALYSER --> RULES
    ANALYSER --> ML
    RULES --> AI
    ML --> AI

    AI --> ALERT
    ALERT --> API
```

## 3.2 Architecture Components

### A. Frontend Layer

The frontend provides the user interface for database monitoring and performance diagnosis.

Responsibilities:

- Database connection management.
- Database health overview.
- Query performance monitoring.
- Query execution plan visualisation.
- Index usage analysis.
- Connection monitoring.
- Lock monitoring.
- Anomaly and alert presentation.
- AI-generated diagnostic reports.
- Historical performance charts.

### B. Backend API Layer

The backend provides REST APIs through FastAPI.

Responsibilities:

- Managing database connection profiles.
- Performing connection health checks.
- Exposing monitoring information.
- Retrieving historical metrics.
- Triggering query analysis.
- Returning execution plan information.
- Managing diagnostics and alerts.
- Validating incoming requests.

### C. Monitoring and Collection Layer

This layer periodically connects to PostgreSQL and collects database statistics.

Responsibilities:

- Querying PostgreSQL system views.
- Collecting query execution statistics.
- Capturing active connection information.
- Collecting table and index statistics.
- Detecting blocking transactions.
- Calculating metric differences between snapshots.
- Storing historical monitoring data.

The initial implementation will use a lightweight asynchronous Python scheduler.

### D. Query Analysis Layer

This layer interprets the collected database information.

Responsibilities:

- Identifying slow queries.
- Parsing query execution plans.
- Detecting expensive execution operations.
- Analysing index utilisation.
- Identifying potential query bottlenecks.
- Generating structured diagnostic evidence.

### E. Intelligence Layer

This layer combines rule-based analysis and machine learning.

Responsibilities:

- Identifying abnormal query behaviour.
- Detecting performance deviations.
- Classifying database issues.
- Generating diagnostic explanations.
- Suggesting potential optimisations.

### F. Metadata Storage Layer

DBDoctor will maintain its own metadata database, separate from the monitored application's database.

It will store:

- Registered database connection profiles.
- Monitoring snapshots.
- Query fingerprints.
- Query performance history.
- Execution plan snapshots.
- Alerts.
- Diagnostic results.
- Index recommendations.
- Benchmark results.

For the local development version, the metadata database can be a separate PostgreSQL database on the same local PostgreSQL server.

This separation prevents monitoring history from being mixed with the monitored application's business records.

---

# 4. Technology Stack

The project will use free and open-source technologies wherever possible.

## 4.1 Backend Technologies

| Technology | Purpose |
|---|---|
| Python 3.12+ | Main backend and analysis language |
| FastAPI | REST API framework |
| Uvicorn | ASGI application server |
| SQLAlchemy 2.x | Metadata database integration and connection management |
| Psycopg 3 | PostgreSQL connectivity |
| Alembic | Database schema migrations |
| Pydantic | Request and response validation |
| Pydantic Settings | Environment-based configuration |
| NumPy | Numerical data processing |
| scikit-learn | Anomaly detection and machine learning |
| Pandas | Historical metric processing and analysis |
| SQLGlot (optional) | SQL parsing and query structure analysis |
| python-dotenv | Local environment configuration |
| Pytest | Backend testing |
| HTTPX | API testing |

### Backend Responsibilities

Python will handle:

- PostgreSQL monitoring queries.
- Performance metric collection.
- Query normalisation and fingerprinting.
- Execution plan interpretation.
- Database diagnostic rules.
- Index recommendation analysis.
- Anomaly detection.
- Alert generation.
- REST API requests.
- Historical performance processing.

## 4.2 Database Technologies

| Technology | Purpose |
|---|---|
| PostgreSQL | Primary monitored database |
| pg_stat_statements | Aggregated SQL execution statistics |
| PostgreSQL system catalogues | Database metadata |
| PostgreSQL statistics views | Database monitoring |
| Redis (optional) | Temporary caching and alert-related state |

### PostgreSQL Responsibilities

PostgreSQL will provide:

- Query execution statistics.
- Active connection information.
- Table and index statistics.
- Lock monitoring.
- Buffer-related statistics.
- Database activity information.
- Execution plans.
- Database metadata.

The `pg_stat_statements` extension will be enabled for monitoring aggregated SQL execution statistics.

It must be included in PostgreSQL's `shared_preload_libraries` configuration and the PostgreSQL server must be restarted after enabling it.

## 4.3 Frontend Technologies

| Technology | Purpose |
|---|---|
| React | Frontend framework |
| TypeScript | Type safety |
| Vite | Frontend build tool and development server |
| Tailwind CSS | Styling |
| Recharts | Performance charts |
| Axios | HTTP communication |
| Lucide React | Icon library |

### Frontend Responsibilities

- Database overview dashboard.
- Query performance tables.
- Interactive execution plan explorer.
- Index utilisation visualisation.
- Connection and lock status panels.
- Anomaly detection charts.
- AI diagnosis interface.
- Alert history.
- Performance comparison charts.

## 4.4 Development and Testing Tools

| Tool | Purpose |
|---|---|
| Visual Studio Code | Development environment |
| Git | Version control |
| GitHub | Source code hosting |
| PostgreSQL | Local database server |
| pgAdmin | Database administration |
| Postman | API testing |
| Docker Desktop (optional) | Containerisation |
| Docker Compose (optional) | Local service orchestration |
| pytest | Backend testing |
| Vitest | Frontend unit testing |
| Playwright (optional) | Browser-based integration testing |

**Cost objective:** The core platform will work without paid APIs, commercial database services or mandatory cloud infrastructure.

Redis and Docker are optional additions rather than dependencies for the first working version.

---

# 5. Database Architecture and Data Modelling

DBDoctor will maintain two logical database environments:

1. The monitored PostgreSQL database.
2. The internal DBDoctor metadata database.

## 5.1 Monitored Database

This is the PostgreSQL database being analysed.

It may belong to another application, such as:

- An e-commerce platform.
- A recruitment management application.
- A banking application.
- An inventory management system.
- A SaaS application.

DBDoctor will initially support PostgreSQL as its monitoring target.

The monitoring account will use restricted privileges and will not have permission to modify application tables.

## 5.2 DBDoctor Metadata Database

The metadata database will maintain all information collected by DBDoctor.

### Proposed Tables

#### 1. `monitored_targets`

Stores database connection profiles.

| Column | Description |
|---|---|
| id | Primary key |
| target_name | User-defined database name |
| host | Database hostname |
| port | PostgreSQL port |
| database_name | Target database |
| username | Monitoring username |
| ssl_mode | Connection security configuration |
| status | Connection status |
| created_at | Profile creation time |

Database passwords must not be stored as plaintext in the application database.

The initial local version will use environment-based credentials. Secure credential management can be added when multi-target support is expanded.

#### 2. `collection_runs`

Records every monitoring execution.

| Column | Description |
|---|---|
| id | Primary key |
| target_id | Monitored database |
| started_at | Collection start time |
| completed_at | Collection end time |
| status | Success or failure |
| error_message | Collection error, if any |

#### 3. `metric_snapshots`

Stores periodic database monitoring information.

| Column | Description |
|---|---|
| id | Primary key |
| target_id | Database reference |
| sampled_at | Collection timestamp |
| active_connections | Active connections |
| idle_connections | Idle connections |
| idle_in_transaction | Idle transaction count |
| max_connections | Maximum connections |
| database_size_bytes | Database size |
| deadlock_count | Observed deadlock counter |
| cache_hit_ratio | Calculated cache hit ratio |

Additional metrics may be added as the monitoring engine develops.

#### 4. `query_fingerprints`

Stores unique query identities and descriptive information.

| Column | Description |
|---|---|
| id | Primary key |
| target_id | Database reference |
| query_id | PostgreSQL query identifier |
| normalized_query | Normalised SQL text |
| first_seen_at | First observation |
| last_seen_at | Most recent observation |

#### 5. `query_stat_snapshots`

Stores historical query statistics.

| Column | Description |
|---|---|
| id | Primary key |
| fingerprint_id | Query reference |
| sampled_at | Snapshot time |
| calls | Execution count |
| total_exec_time | Total execution time |
| mean_exec_time | Average execution time |
| max_exec_time | Maximum execution time |
| stddev_exec_time | Execution-time variation |
| rows_returned | Rows processed |
| shared_blks_hit | Shared buffer hits |
| shared_blks_read | Shared buffer reads |
| temp_blks_read | Temporary block reads |

These values will be obtained from PostgreSQL statistics and stored as snapshots.

#### 6. `plan_snapshots`

Stores collected query execution plans.

| Column | Description |
|---|---|
| id | Primary key |
| fingerprint_id | Query reference |
| captured_at | Capture time |
| plan_json | Structured execution plan |
| planning_time | Planning time when available |
| execution_time | Actual execution time when measured |
| plan_hash | Plan comparison fingerprint |

#### 7. `alerts`

Stores performance alerts.

| Column | Description |
|---|---|
| id | Primary key |
| target_id | Database reference |
| query_id | Related query, if applicable |
| severity | Information, warning or critical |
| alert_type | Type of performance issue |
| description | Alert explanation |
| detected_at | Detection time |
| resolved_at | Resolution time |
| status | Open, acknowledged or resolved |

#### 8. `diagnoses`

Stores diagnostic results.

| Column | Description |
|---|---|
| id | Primary key |
| alert_id | Related alert |
| diagnosis_type | Identified issue |
| evidence | Supporting database observations |
| explanation | Diagnostic explanation |
| confidence | Confidence or rule classification |
| generated_at | Diagnosis timestamp |

#### 9. `index_recommendations`

Stores proposed indexing changes.

| Column | Description |
|---|---|
| id | Primary key |
| target_id | Database reference |
| table_name | Related table |
| recommended_columns | Suggested index columns |
| index_type | Proposed index type |
| reasoning | Recommendation explanation |
| status | Pending, tested, rejected or accepted |
| benchmark_result | Observed performance comparison |

#### 10. `benchmark_results`

Stores before-and-after performance measurements.

It will include:

- Query fingerprint.
- Test dataset details.
- Index configuration.
- Before-optimization execution plan.
- After-optimization execution plan.
- Before-optimization execution time.
- After-optimization execution time.
- Benchmark timestamp.

All tables will use appropriate primary keys, foreign keys, indexes and constraints.

Alembic will manage schema migrations.

---

# 6. Monitoring and Data Collection Pipeline

The monitoring pipeline is responsible for retrieving information from PostgreSQL and making it available to the analysis engine.

## 6.1 Data Collection Process

```mermaid
flowchart TD
    A["Start Monitoring Cycle"]
    B["Verify PostgreSQL Connection"]
    C["Collect pg_stat_activity"]
    D["Collect pg_stat_statements"]
    E["Collect Table and Index Statistics"]
    F["Collect Lock Information"]
    G["Normalise and Validate Metrics"]
    H["Calculate Counter Differences"]
    I["Store Historical Snapshots"]
    J["Trigger Performance Analysis"]
    K["Generate Alerts and Diagnoses"]

    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
    F --> G
    G --> H
    H --> I
    I --> J
    J --> K
```

## 6.2 Monitoring Frequency

The collection interval will be configurable.

Initial proposed configuration:

- Connection monitoring: Every 15 seconds.
- Query statistics: Every 30 seconds.
- Table and index statistics: Every 60 seconds.
- Lock monitoring: Every 15 seconds.
- Historical summaries: Periodically.

These values are initial development settings and will be configurable.

Monitoring frequency will be adjusted according to resource consumption.

## 6.3 Cumulative Statistics Handling

An important implementation detail is that many PostgreSQL statistics are cumulative counters.

For example, `pg_stat_statements` reports aggregated execution statistics.

DBDoctor will maintain successive snapshots and calculate counter differences to estimate activity during each monitoring interval.

For example:

```text
Previous Total Execution Time: 10,000 ms
Current Total Execution Time: 13,000 ms

Interval Execution Time: 3,000 ms
```

The same principle will be applied to execution counts and buffer counters.

The collector will detect statistics resets, disappearing query entries and counter inconsistencies instead of treating negative differences as valid measurements.

Since `pg_stat_statements` aggregates query statistics, it does not provide an individual latency measurement for every execution or an exact per-query P95 latency.

The initial platform will therefore report metrics that can actually be obtained from PostgreSQL's statistics views. Percentile latency measurement can be introduced later through application-level instrumentation.

---

# 7. Query Analysis and Diagnostic Engine

The query analysis engine is one of the most important backend components.

It will analyse collected query statistics and identify potential performance bottlenecks.

## 7.1 Query Analysis Workflow

```mermaid
flowchart TD
    A["Collected Query Statistics"]
    B["Normalise Query Fingerprint"]
    C["Calculate Performance Metrics"]
    D["Check Slow Query Thresholds"]
    E["Inspect Query Execution Plan"]
    F["Analyse Scan and Join Operations"]
    G["Evaluate Existing Indexes"]
    H["Generate Diagnostic Evidence"]
    I["Create Recommendations"]

    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
    F --> G
    G --> H
    H --> I
```

## 7.2 Query Fingerprinting

The system will identify query patterns using PostgreSQL query identifiers wherever available.

Normalised query fingerprints will allow the platform to group repeated query structures and compare their performance over time.

Sensitive values will be redacted wherever possible.

## 7.3 Query Plan Parsing

Execution plans will be retrieved in JSON format and processed by the backend.

The parser will extract:

- Plan node types.
- Relation names.
- Index names.
- Estimated rows.
- Actual rows when available.
- Estimated startup and total costs.
- Actual execution timing.
- Buffer information when available.
- Join strategies.
- Filter conditions.

The parsed data will be converted into a structured representation for further diagnosis and frontend visualisation.

## 7.4 Rule-Based Diagnosis

Initial diagnostic rules will include:

| Condition | Potential Diagnosis |
|---|---|
| High execution time | Slow query |
| Large sequential scan with selective filtering | Potential missing index |
| High rows removed by filter | Inefficient filtering |
| Large estimated-versus-actual row difference | Cardinality estimation issue |
| High connection utilisation | Connection pressure |
| Waiting lock with blocking PID | Lock contention |
| Increased temporary block usage | Potential expensive sort or hash operation |
| Rising query execution time | Possible performance regression |

The rules will consider database context rather than treating individual indicators as absolute proof of a problem.

---

# 8. Machine Learning and AI Architecture

DBDoctor will use machine learning as an additional diagnostic mechanism rather than making the entire platform dependent on a paid LLM API.

## 8.1 Isolation Forest

The initial machine learning algorithm will be Isolation Forest.

Library:

`sklearn.ensemble.IsolationForest`

It will identify unusual observations in historical database performance data.

### Input Features

- Average query execution time.
- Execution count.
- Total execution time.
- Rows returned per call.
- Shared block reads.
- Temporary block reads.
- Connection utilisation.
- Historical performance changes.

### Output

Each observation will be classified as:

- Normal behaviour.
- Potential anomaly.

The platform will retain historical metrics for comparison and model evaluation.

During the initial collection period, rule-based detection will remain active until sufficient historical data is available.

## 8.2 AI Diagnostic Explanation Engine

The diagnostic explanation engine will transform structured findings into human-readable reports.

It will use:

1. Database monitoring evidence.
2. Query execution plan information.
3. Rule-based diagnostic results.
4. Machine learning anomaly information.
5. Index utilisation analysis.

The first implementation will use deterministic Python-based explanations, making it entirely free and independent of external APIs.

An optional local LLM integration may be introduced later through Ollama. This will not be required for the core system because running a local language model can consume substantial system memory.

The system will never use an LLM as the sole source of truth for database recommendations.

---

# 9. Index Advisor and Query Optimisation

The Index Advisor will evaluate whether existing database indexes are appropriate for the observed query workload.

## 9.1 Index Recommendation Workflow

```mermaid
flowchart TD
    A["Identify Slow Query"]
    B["Inspect SQL Predicates"]
    C["Analyse Query Execution Plan"]
    D["Retrieve Existing Index Information"]
    E["Evaluate Column Selectivity"]
    F["Generate Candidate Index"]
    G["Benchmark in Test Environment"]
    H["Compare Before and After Results"]
    I["Present Recommendation to User"]

    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
    F --> G
    G --> H
    H --> I
```

## 9.2 Performance Comparison

The system will compare:

- Execution time.
- Query execution plan.
- Scan type.
- Rows examined.
- Buffer reads and hits.
- Planning time.
- Index overhead where measurable.

Benchmarking will use a controlled test database or disposable copy.

Recommendations will be presented for human review.

DBDoctor will not automatically modify production schemas.

---

# 10. Frontend Dashboard Design

The frontend will provide an interactive database monitoring interface.

The application will use React, TypeScript, Tailwind CSS and Recharts.

## 10.1 Dashboard Pages

### A. Overview Dashboard

Displays:

- Connected database information.
- Database health indicators.
- Active connections.
- Database size.
- Slow query count.
- Recent performance anomalies.
- Open alerts.
- Query performance trends.

### B. Query Monitor

Displays:

- Query fingerprints.
- Normalised SQL statements.
- Average execution times.
- Total execution time.
- Execution counts.
- Rows returned.
- Buffer statistics.
- Slow query classifications.

Features:

- Search and filtering.
- Query sorting.
- Query detail view.
- Historical performance comparison.

### C. Query Plan Explorer

Displays:

- Query execution plan.
- Sequential scans.
- Index scans.
- Join operations.
- Sort operations.
- Estimated versus actual rows.
- Execution time information.

The frontend will visualise the plan as a hierarchical tree wherever possible.

### D. Index Advisor

Displays:

- Existing indexes.
- Index utilisation.
- Potential unused indexes.
- Candidate index recommendations.
- Recommendation explanations.
- Benchmark comparisons.

### E. Connection Monitor

Displays:

- Active connections.
- Idle connections.
- Maximum connection limit.
- Connection utilisation.
- Long-running transactions.
- Connection warnings.

### F. Lock Monitor

Displays:

- Active locks.
- Waiting queries.
- Blocking processes.
- Blocked transactions.
- Deadlock-related statistics.

### G. AI Diagnosis

Displays:

- Detected problems.
- Diagnostic evidence.
- Severity.
- Potential cause.
- Recommended investigation.
- Historical issue information.

### H. Performance History

Displays:

- Query execution trends.
- Changes in database activity.
- Anomaly history.
- Performance regression events.
- Optimisation benchmark results.

---

# 11. Backend API Design

The backend will expose REST endpoints through FastAPI.

Initial planned API structure:

| HTTP Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/v1/health` | Application health check |
| POST | `/api/v1/targets` | Register database profile |
| GET | `/api/v1/targets` | Retrieve registered databases |
| GET | `/api/v1/targets/{id}/status` | Check target connection |
| GET | `/api/v1/overview` | Retrieve database overview |
| GET | `/api/v1/metrics` | Retrieve monitoring metrics |
| GET | `/api/v1/metrics/history` | Retrieve historical metrics |
| GET | `/api/v1/queries` | Retrieve query statistics |
| GET | `/api/v1/queries/{id}` | Retrieve query details |
| POST | `/api/v1/queries/{id}/explain` | Request controlled query-plan analysis |
| GET | `/api/v1/indexes` | Retrieve index information |
| GET | `/api/v1/indexes/recommendations` | Retrieve index recommendations |
| GET | `/api/v1/connections` | Retrieve connection statistics |
| GET | `/api/v1/locks` | Retrieve locking information |
| GET | `/api/v1/alerts` | Retrieve performance alerts |
| GET | `/api/v1/diagnoses` | Retrieve diagnostic reports |
| GET | `/api/v1/benchmarks` | Retrieve benchmark history |

All endpoints will use Pydantic request and response schemas.

The API design may evolve as implementation requirements become clearer.

---

# 12. Complete Project Directory Structure

The repository will follow a modular full-stack architecture.

```text
DBDoctor/
│
├── README.md
├── .gitignore
├── .env.example
├── LICENSE
│
├── docs/
│   ├── architecture.md
│   ├── database-design.md
│   ├── api-documentation.md
│   ├── monitoring-setup.md
│   ├── security.md
│   ├── benchmarking.md
│   └── screenshots/
│
├── backend/
│   │
│   ├── pyproject.toml
│   ├── alembic.ini
│   │
│   ├── app/
│   │   ├── main.py
│   │   │
│   │   ├── api/
│   │   │   └── v1/
│   │   │       ├── router.py
│   │   │       └── endpoints/
│   │   │           ├── health.py
│   │   │           ├── targets.py
│   │   │           ├── overview.py
│   │   │           ├── metrics.py
│   │   │           ├── queries.py
│   │   │           ├── query_plans.py
│   │   │           ├── indexes.py
│   │   │           ├── connections.py
│   │   │           ├── locks.py
│   │   │           ├── alerts.py
│   │   │           ├── diagnoses.py
│   │   │           └── benchmarks.py
│   │   │
│   │   ├── core/
│   │   │   ├── config.py
│   │   │   ├── logging.py
│   │   │   └── security.py
│   │   │
│   │   ├── db/
│   │   │   ├── metadata_database.py
│   │   │   ├── target_database.py
│   │   │   ├── session.py
│   │   │   └── migrations.py
│   │   │
│   │   ├── models/
│   │   │   ├── target.py
│   │   │   ├── metric_snapshot.py
│   │   │   ├── query_fingerprint.py
│   │   │   ├── query_stat_snapshot.py
│   │   │   ├── plan_snapshot.py
│   │   │   ├── alert.py
│   │   │   ├── diagnosis.py
│   │   │   ├── recommendation.py
│   │   │   └── benchmark.py
│   │   │
│   │   ├── schemas/
│   │   │   ├── target.py
│   │   │   ├── metrics.py
│   │   │   ├── query.py
│   │   │   ├── plan.py
│   │   │   ├── alert.py
│   │   │   └── diagnosis.py
│   │   │
│   │   ├── repositories/
│   │   │   ├── target_repository.py
│   │   │   ├── metrics_repository.py
│   │   │   ├── query_repository.py
│   │   │   ├── alert_repository.py
│   │   │   └── diagnosis_repository.py
│   │   │
│   │   ├── collectors/
│   │   │   ├── base_collector.py
│   │   │   ├── activity_collector.py
│   │   │   ├── query_stats_collector.py
│   │   │   ├── table_stats_collector.py
│   │   │   ├── index_stats_collector.py
│   │   │   ├── connection_collector.py
│   │   │   └── lock_collector.py
│   │   │
│   │   ├── analyzers/
│   │   │   ├── slow_query_analyzer.py
│   │   │   ├── execution_plan_parser.py
│   │   │   ├── query_analyzer.py
│   │   │   ├── index_advisor.py
│   │   │   ├── connection_analyzer.py
│   │   │   ├── lock_analyzer.py
│   │   │   └── performance_analyzer.py
│   │   │
│   │   ├── intelligence/
│   │   │   ├── rule_engine.py
│   │   │   ├── anomaly_detector.py
│   │   │   ├── feature_extractor.py
│   │   │   ├── diagnosis_engine.py
│   │   │   └── explanation_generator.py
│   │   │
│   │   ├── services/
│   │   │   ├── monitoring_service.py
│   │   │   ├── query_service.py
│   │   │   ├── diagnosis_service.py
│   │   │   ├── alert_service.py
│   │   │   └── benchmark_service.py
│   │   │
│   │   ├── tasks/
│   │   │   └── monitoring_scheduler.py
│   │   │
│   │   └── utils/
│   │       ├── sql_normalizer.py
│   │       ├── sql_redactor.py
│   │       ├── metric_calculator.py
│   │       └── plan_utils.py
│   │
│   ├── alembic/
│   │   └── versions/
│   │
│   └── tests/
│       ├── test_collectors.py
│       ├── test_query_analyzer.py
│       ├── test_plan_parser.py
│       ├── test_index_advisor.py
│       ├── test_anomaly_detector.py
│       ├── test_diagnosis_engine.py
│       └── test_api.py
│
├── frontend/
│   │
│   ├── package.json
│   ├── vite.config.ts
│   ├── tsconfig.json
│   ├── index.html
│   │
│   └── src/
│       ├── main.tsx
│       ├── App.tsx
│       │
│       ├── api/
│       │   ├── client.ts
│       │   ├── metrics.ts
│       │   ├── queries.ts
│       │   └── diagnoses.ts
│       │
│       ├── components/
│       │   ├── layout/
│       │   ├── charts/
│       │   ├── tables/
│       │   ├── cards/
│       │   ├── alerts/
│       │   └── common/
│       │
│       ├── pages/
│       │   ├── Dashboard.tsx
│       │   ├── QueryMonitor.tsx
│       │   ├── QueryExplorer.tsx
│       │   ├── IndexAdvisor.tsx
│       │   ├── ConnectionMonitor.tsx
│       │   ├── LockMonitor.tsx
│       │   ├── Diagnostics.tsx
│       │   └── PerformanceHistory.tsx
│       │
│       ├── hooks/
│       ├── types/
│       ├── utils/
│       └── styles/
│
├── scripts/
│   ├── setup_monitoring_role.sql
│   ├── enable_pg_stat_statements.sql
│   ├── generate_test_data.py
│   ├── generate_slow_queries.py
│   ├── seed_demo_data.py
│   └── run_benchmarks.py
│
├── samples/
│   ├── query_plans/
│   ├── benchmark_results/
│   └── sample_metrics/
│
└── docker-compose.yml
```

The directory structure represents the intended architecture. Some modules and files will be introduced incrementally during development rather than created all at once.

---

# 13. Development Environment and Local Setup

DBDoctor is designed as a local-first application and will be developed on Windows.

The initial target environment is a laptop with:

- Intel Core i7 processor.
- 16 GB RAM.
- Approximately 300 GB available disk storage.
- Windows 10/11 64-bit.

The application does not require a dedicated GPU.

## 13.1 Prerequisites

Install:

1. Python 3.12 or a compatible supported Python release.
2. Node.js compatible with the chosen Vite release.
3. PostgreSQL.
4. Visual Studio Code.
5. Git.
6. pgAdmin (optional but recommended).

Docker Desktop and Redis are optional for the initial version.

## 13.2 Backend Setup

Open PowerShell in the project directory.

```powershell
cd DBDoctor

cd backend

python -m venv .venv

.venv\Scripts\Activate.ps1
```

Install the backend dependencies:

```powershell
pip install -e ".[dev]"
```

Create the environment file:

```powershell
Copy-Item .env.example .env
```

Update the environment configuration with the local database connection details.

## 13.3 Frontend Setup

Open another terminal:

```powershell
cd DBDoctor\frontend

npm install
```

Start the frontend development server:

```powershell
npm run dev
```

The Vite development server will normally be available at:

```text
http://localhost:5173
```

## 13.4 Backend Execution

From the backend directory:

```powershell
uvicorn app.main:app --reload
```

The FastAPI backend will normally be available at:

```text
http://127.0.0.1:8000
```

API documentation:

```text
http://127.0.0.1:8000/docs
```

---

# 14. PostgreSQL Monitoring Configuration

DBDoctor requires PostgreSQL monitoring permissions and the `pg_stat_statements` extension.

## 14.1 Enable pg_stat_statements

Update the PostgreSQL configuration file.

Add or update:

```conf
shared_preload_libraries = 'pg_stat_statements'
```

Preserve other already-configured preload libraries.

Restart the PostgreSQL service after making this change.

Connect to the monitored database and execute:

```sql
CREATE EXTENSION IF NOT EXISTS pg_stat_statements;
```

The extension will then provide query statistics through its PostgreSQL views.

## 14.2 Monitoring Account

DBDoctor will connect using a dedicated monitoring account.

The monitoring account should have the minimum privileges required to collect database statistics.

For example:

```sql
CREATE ROLE dbdoctor_monitor
LOGIN
PASSWORD 'replace_with_local_password';

GRANT CONNECT ON DATABASE app_database
TO dbdoctor_monitor;

GRANT pg_monitor TO dbdoctor_monitor;
```

Additional privileges may be configured depending on PostgreSQL version, extension permissions and whether query text from other database users needs to be inspected.

The monitoring account must not have application-table modification permissions or unnecessary administrative privileges.

## 14.3 Environment Configuration

Example `.env.example`:

```env
APP_ENV=development
APP_HOST=127.0.0.1
APP_PORT=8000

MONITORED_DB_HOST=127.0.0.1
MONITORED_DB_PORT=5432
MONITORED_DB_NAME=app_database
MONITORED_DB_USER=dbdoctor_monitor
MONITORED_DB_PASSWORD=

METADATA_DB_HOST=127.0.0.1
METADATA_DB_PORT=5432
METADATA_DB_NAME=dbdoctor_meta
METADATA_DB_USER=dbdoctor_app
METADATA_DB_PASSWORD=

MONITORING_INTERVAL_SECONDS=30

SLOW_QUERY_THRESHOLD_MS=500

ENABLE_ANOMALY_DETECTION=true
ENABLE_REDIS=false

REDIS_URL=redis://localhost:6379/0

LOG_LEVEL=INFO
```

The actual `.env` file must never be committed to GitHub.

---

# 15. Performance Testing and Benchmarking

A major objective of DBDoctor is to demonstrate measurable improvements in database performance.

The project will use synthetic data to reproduce different database workloads.

## 15.1 Synthetic Dataset Generation

Python scripts will generate test records for tables such as:

- Users.
- Candidates.
- Jobs.
- Applications.
- Transactions.
- Products.
- Activity logs.

The database will be tested with progressively larger datasets:

| Dataset | Approximate Scale |
|---|---:|
| Beginner | 10,000 records |
| Intermediate | 100,000 records |
| Advanced | 500,000 records |
| Stress test | 1,000,000 records |

These are configurable benchmark targets rather than fixed hardware performance promises.

## 15.2 Benchmark Scenarios

### Scenario 1: Missing Index

Execute a query against a large table without a suitable index.

Capture its execution plan and execution time.

Create a suitable index in the test environment.

Execute the query again and compare the results.

### Scenario 2: Composite Index Optimisation

Create queries containing multiple filtering conditions.

Compare execution plans before and after introducing composite indexes.

### Scenario 3: Expensive Joins

Generate queries involving large datasets and multiple joins.

Compare different join strategies and execution plans.

### Scenario 4: Connection Pressure

Simulate multiple simultaneous database connections.

Observe connection utilisation, query response behaviour and connection pool pressure.

### Scenario 5: Lock Contention

Create multiple concurrent transactions that access overlapping records.

Observe blocking processes and lock waiting behaviour.

### Scenario 6: Query Performance Regression

Execute queries under a stable baseline.

Introduce a workload change or inefficient query pattern.

Evaluate whether DBDoctor detects the resulting performance deviation.

## 15.3 Benchmark Evaluation

For each experiment, DBDoctor will capture:

- Dataset size.
- Query structure.
- Index configuration.
- Execution plan.
- Planning time.
- Execution time.
- Buffer reads and hits.
- Rows processed.
- Before-and-after performance measurements.

The benchmark results will be documented with charts and reproducible SQL scripts.

All numerical performance claims in the project documentation will be based on actual measurements.

---

# 16. Testing Strategy

DBDoctor will use multiple levels of testing.

## 16.1 Unit Testing

Pytest will be used to test individual backend components.

Examples:

- Query normalisation.
- SQL fingerprint generation.
- Metric calculations.
- Query classification.
- Execution plan parsing.
- Index recommendation rules.
- Anomaly detection.
- Diagnostic explanation generation.

## 16.2 Integration Testing

The application will be tested against a real local PostgreSQL instance.

Tests will verify:

- PostgreSQL connectivity.
- Monitoring permissions.
- Statistics collection.
- Query monitoring.
- Metadata persistence.
- API responses.
- Database disconnection and reconnection.
- Statistics reset handling.

## 16.3 Frontend Testing

Vitest will test:

- Dashboard components.
- Metric visualisation.
- Query tables.
- Alert components.
- Data formatting.
- Error and loading states.

Playwright can later be used for full browser-based workflows.

## 16.4 Performance Testing

Performance tests will verify:

- Monitoring overhead.
- Data collection duration.
- Query analysis execution time.
- Historical metric retrieval.
- API response time.
- Behaviour under larger datasets.

---

# 17. Security and Reliability

Security is an important part of a database monitoring tool because it interacts with potentially sensitive database information.

DBDoctor will follow a read-only monitoring approach.

## 17.1 Read-Only Monitoring

- Use a dedicated PostgreSQL monitoring account.
- Do not grant unnecessary administrative privileges.
- Do not modify application records.
- Do not automatically create or delete indexes.
- Do not terminate database sessions automatically.
- Do not execute arbitrary SQL supplied by external users.

## 17.2 Credential Security

- Keep credentials in local environment variables.
- Exclude `.env` from version control.
- Never expose connection strings through frontend APIs.
- Redact secrets from logs.
- Avoid plaintext password storage.
- Use secure connection settings when monitoring remote databases is introduced.

## 17.3 Query Privacy

Database query text can contain sensitive information.

DBDoctor will:

- Prefer normalised query text.
- Avoid storing unnecessary parameter values.
- Redact sensitive literals wherever possible.
- Limit query-text visibility to authorised monitoring users.
- Avoid sending database credentials or raw sensitive query data to external AI services.

## 17.4 Controlled Query Execution

`EXPLAIN` will be the default query-plan inspection mechanism.

`EXPLAIN ANALYZE` will require explicit approval and a controlled test environment because it actually executes the statement.

The initial implementation will restrict this benchmarking functionality to approved read-only test queries.

## 17.5 Local Application Security

The development server will bind to localhost by default.

Remote monitoring and multi-user access will require additional authentication and network security controls before being enabled.

---

# 18. Laptop Resource Optimisation

DBDoctor is intended to run on a standard development laptop with 16 GB RAM.

The initial architecture deliberately avoids large-scale infrastructure requirements.

### Resource-conscious decisions

- Use a single local PostgreSQL instance.
- Keep the monitoring scheduler lightweight.
- Collect statistics at configurable intervals.
- Avoid unnecessary parallel database connections.
- Store only useful historical snapshots.
- Use small machine learning models.
- Start without Redis.
- Avoid mandatory LLM inference.
- Use native PostgreSQL installation on Windows.
- Introduce Docker only when it provides a clear development benefit.

### Optional Redis Integration

Redis may be introduced later for:

- Caching frequently requested dashboard summaries.
- Temporary alert state.
- Reducing repeated metadata queries.
- Storing short-lived monitoring information.

Redis is not necessary for the first working version.

### Optional Local LLM Integration

Ollama may be evaluated later for natural-language explanations.

This will remain optional because the core diagnosis engine must function without GPU acceleration or an external API.

---

# 19. Development Roadmap

DBDoctor will be developed incrementally.

## Phase 1: Project Foundation

- Set up the GitHub repository.
- Create the backend and frontend applications.
- Configure PostgreSQL.
- Configure environment variables.
- Establish database connections.
- Implement health-check endpoints.

**Expected outcome:** A working full-stack application with database connectivity.

## Phase 2: PostgreSQL Monitoring

- Enable `pg_stat_statements`.
- Create the monitoring account.
- Implement activity collection.
- Implement query statistics collection.
- Implement table and index statistics collection.
- Implement connection monitoring.
- Implement lock monitoring.

**Expected outcome:** DBDoctor can retrieve actual PostgreSQL performance statistics.

## Phase 3: Slow Query Detection

- Normalise query fingerprints.
- Calculate monitoring interval statistics.
- Configure query thresholds.
- Classify slow queries.
- Store historical query snapshots.
- Implement query search and filtering.

**Expected outcome:** A working slow-query monitoring engine.

## Phase 4: Query Plan Analysis

- Collect structured query plans.
- Implement the execution plan parser.
- Detect sequential scans and expensive operations.
- Compare estimated and actual execution information.
- Display execution plans in the frontend.

**Expected outcome:** A functional query execution plan analyser.

## Phase 5: Index Advisor

- Collect existing index information.
- Calculate index utilisation indicators.
- Analyse frequently filtered columns.
- Generate candidate indexes.
- Explain recommendations.
- Benchmark optimisations in a controlled test database.

**Expected outcome:** A database indexing recommendation system.

## Phase 6: Connection and Lock Analysis

- Implement connection utilisation monitoring.
- Identify long-running transactions.
- Detect blocking queries.
- Analyse locks.
- Display connection and lock alerts.

**Expected outcome:** A database connection and transaction monitoring module.

## Phase 7: AI and Anomaly Detection

- Develop the rule-based diagnosis engine.
- Create the performance feature extraction pipeline.
- Implement Isolation Forest.
- Build historical anomaly detection.
- Generate diagnostic reports.
- Evaluate recommendation quality.

**Expected outcome:** An intelligent database performance diagnosis module.

## Phase 8: Dashboard and Visualisation

- Complete the overview dashboard.
- Implement query monitoring tables.
- Build execution plan visualisation.
- Add index recommendations.
- Add anomaly charts.
- Add alert management.
- Add historical performance views.

**Expected outcome:** A complete interactive monitoring interface.

## Phase 9: Testing and Documentation

- Generate large synthetic datasets.
- Execute performance experiments.
- Compare optimised and unoptimised queries.
- Test database failure scenarios.
- Measure monitoring overhead.
- Complete technical documentation.
- Prepare screenshots and benchmark reports.

**Expected outcome:** A reproducible and documented portfolio project.

---

# 20. Future Enhancements

After completing the core platform, the following features may be considered:

1. Support for multiple PostgreSQL database connections.
2. Optional MySQL monitoring adapter.
3. Local LLM-powered diagnostic explanations.
4. Advanced query regression detection.
5. Automated benchmark orchestration.
6. PostgreSQL configuration analysis.
7. Historical query-plan comparison.
8. Database capacity forecasting.
9. Advanced index recommendation strategies.
10. Containerised deployment.
11. Database health reporting.
12. Exportable diagnostic reports.
13. Multi-user dashboard with role-based access.
14. Monitoring alert notifications.

These enhancements are outside the initial MVP scope unless required during development.

---

# 21. Project Deliverables

The completed project is intended to provide:

- A working PostgreSQL monitoring backend.
- A React and TypeScript dashboard.
- A query performance analysis engine.
- A query execution plan parser.
- An index recommendation engine.
- A connection and lock monitoring module.
- A machine learning anomaly detector.
- An evidence-based diagnostic engine.
- Historical performance storage.
- Reproducible benchmark scripts.
- Synthetic database workloads.
- Backend and frontend tests.
- Architecture and API documentation.
- Demonstration screenshots.
- A complete GitHub repository.

---

# 22. Learning Outcomes

Building DBDoctor will provide practical exposure to several important computer science and software engineering areas.

### Database Management Systems

- PostgreSQL architecture.
- SQL query execution.
- Query optimisation.
- B-tree indexing.
- Composite indexes.
- Query execution plans.
- Database statistics.
- Buffer and cache behaviour.
- Database locking.
- Transaction management.
- Connection pooling.

### Backend Engineering

- Python application architecture.
- REST API development.
- Database connectivity.
- SQLAlchemy.
- Database migrations.
- Asynchronous task execution.
- Error handling.
- API testing.

### Machine Learning

- Feature engineering.
- Anomaly detection.
- Isolation Forest.
- Historical baseline modelling.
- Model evaluation.
- False-positive analysis.

### Full-Stack Development

- React.
- TypeScript.
- API integration.
- Dashboard development.
- Data visualisation.
- Performance monitoring interfaces.

### Software Engineering

- Modular architecture.
- Separation of concerns.
- Security and access control.
- Testing and debugging.
- Benchmarking.
- Technical documentation.
- Git-based development.

---

# 23. Project Scope and Limitations

DBDoctor is initially designed as a PostgreSQL-focused monitoring and diagnosis platform.

It is not intended to replace a database administrator, a production-grade observability suite or PostgreSQL's native query planner.

Its recommendations are advisory and must be validated against the actual workload.

Specific limitations of the initial version include:

- Monitoring focuses on PostgreSQL.
- Query execution statistics are aggregated by query fingerprint.
- Exact individual query latency percentiles require additional instrumentation.
- The monitoring system cannot guarantee that every sequential scan is inefficient.
- Index recommendations must be evaluated against write overhead and storage costs.
- Machine learning accuracy depends on the quality and quantity of collected data.
- Local LLM features are optional.
- Distributed monitoring and multi-user authentication are not initial requirements.

The project will prioritise reliability, correctness and explainability over unnecessary automation.

---

# 24. Expected Outcome

The intended outcome is a functional, locally deployable PostgreSQL observability and diagnosis platform that allows developers to understand their database's performance behaviour through a unified interface.

By combining PostgreSQL's native monitoring facilities, Python-based performance analysis, machine learning and an interactive dashboard, DBDoctor aims to bridge the gap between raw database statistics and practical performance optimisation.

The project will demonstrate how database internals, backend engineering, machine learning and full-stack development can be combined to create a practical developer tool.

**DBDoctor: Understand your database. Diagnose the bottlenecks. Optimise with evidence.**

---

# 25. Official Documentation and Technical References

The following resources will be used during development.

### PostgreSQL

- [PostgreSQL Official Documentation](https://www.postgresql.org/docs/)
- [PostgreSQL Monitoring Statistics](https://www.postgresql.org/docs/17/monitoring-stats.html)
- [pg_stat_statements](https://www.postgresql.org/docs/17/pgstatstatements.html)
- [PostgreSQL EXPLAIN](https://www.postgresql.org/docs/17/using-explain.html)
- [PostgreSQL Locks](https://www.postgresql.org/docs/17/explicit-locking.html)

### Backend

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [SQLAlchemy Documentation](https://docs.sqlalchemy.org/en/20/)
- [Alembic Documentation](https://alembic.sqlalchemy.org/)
- [Psycopg Documentation](https://www.psycopg.org/psycopg3/docs/)

### Machine Learning

- [scikit-learn Documentation](https://scikit-learn.org/stable/)
- [Isolation Forest Documentation](https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.IsolationForest.html)
- [Pandas Documentation](https://pandas.pydata.org/docs/)
- [NumPy Documentation](https://numpy.org/doc/)

### Frontend

- [React Documentation](https://react.dev/)
- [TypeScript Documentation](https://www.typescriptlang.org/docs/)
- [Vite Documentation](https://vite.dev/guide/)
- [Tailwind CSS Documentation](https://tailwindcss.com/docs)
- [Recharts Documentation](https://recharts.org/en-US/)

### Additional Tools

- [Redis Documentation](https://redis.io/docs/latest/)
- [Docker Documentation](https://docs.docker.com/)
- [Pytest Documentation](https://docs.pytest.org/)

---

**Project Name:** DBDoctor

**Category:** Database Management Systems, Database Observability, Backend Engineering, Artificial Intelligence and Machine Learning.

**Primary Database:** PostgreSQL

**Backend:** Python, FastAPI

**Frontend:** React, TypeScript, Vite

**Machine Learning:** scikit-learn

**Deployment Approach:** Local-first, with optional containerisation.

**Cost:** Designed to operate using free and open-source software without requiring paid API subscriptions.

**Development Status:** Architecture and requirements defined; implementation to be completed incrementally.
