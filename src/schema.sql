PRAGMA foreign_keys = ON;
CREATE TABLE dim_participant (id TEXT PRIMARY KEY, label TEXT NOT NULL);
CREATE TABLE dim_date (id TEXT PRIMARY KEY, year INTEGER NOT NULL, month INTEGER NOT NULL, day INTEGER NOT NULL);
CREATE TABLE dim_source (id TEXT PRIMARY KEY, label TEXT NOT NULL, kind TEXT NOT NULL, version TEXT NOT NULL);
CREATE TABLE dim_body_system (id TEXT PRIMARY KEY, label TEXT NOT NULL);
CREATE TABLE dim_metric (
 id TEXT PRIMARY KEY, label TEXT NOT NULL, unit TEXT NOT NULL,
 domain TEXT NOT NULL CHECK(domain IN ('health','performance','recovery')),
 aggregation TEXT NOT NULL CHECK(aggregation IN ('mean','sum')),
 definition TEXT NOT NULL
);
CREATE TABLE bridge_metric_system (
 metric_id TEXT REFERENCES dim_metric(id), system_id TEXT REFERENCES dim_body_system(id),
 PRIMARY KEY(metric_id, system_id)
);
CREATE TABLE dim_context (id TEXT PRIMARY KEY, label TEXT NOT NULL);
-- Grain: one metric observation for one participant, source record and time interval.
CREATE TABLE fact_observation (
 id TEXT PRIMARY KEY, participant_id TEXT NOT NULL REFERENCES dim_participant(id),
 date_id TEXT NOT NULL REFERENCES dim_date(id), source_id TEXT NOT NULL REFERENCES dim_source(id),
 metric_id TEXT NOT NULL REFERENCES dim_metric(id), context_id TEXT NOT NULL REFERENCES dim_context(id),
 started_at TEXT NOT NULL, ended_at TEXT NOT NULL,
 value REAL NOT NULL, source_record_id TEXT NOT NULL,
 quality TEXT NOT NULL CHECK(quality IN ('synthetic','measured','estimated','self_reported')),
 UNIQUE(source_id, participant_id, source_record_id, metric_id), CHECK(ended_at >= started_at)
);
CREATE INDEX observation_slice ON fact_observation(participant_id, date_id, metric_id);
-- Notes and advice retain authorship and provenance; they are not numeric facts.
CREATE TABLE fact_document (
 id TEXT PRIMARY KEY, participant_id TEXT NOT NULL REFERENCES dim_participant(id),
 date_id TEXT NOT NULL REFERENCES dim_date(id), source_id TEXT NOT NULL REFERENCES dim_source(id),
 kind TEXT NOT NULL CHECK(kind IN ('clinician_note','advice','training_note')),
 title TEXT NOT NULL, body TEXT NOT NULL, author_role TEXT NOT NULL,
 source_record_id TEXT NOT NULL,
 UNIQUE(source_id, participant_id, source_record_id)
);
CREATE TABLE fact_evidence (
 id TEXT PRIMARY KEY, title TEXT NOT NULL, citation_url TEXT,
 evidence_type TEXT NOT NULL, review_status TEXT NOT NULL, limitations TEXT NOT NULL
);
CREATE TABLE bridge_document_evidence (
 document_id TEXT REFERENCES fact_document(id), evidence_id TEXT REFERENCES fact_evidence(id),
 PRIMARY KEY(document_id, evidence_id)
);
