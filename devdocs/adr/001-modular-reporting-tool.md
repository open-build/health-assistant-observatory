# ADR 001 — one modular tool, shared open contracts

Status: proposed. Work item: #1.

Use a Python/HTMX modular application in one repository, following ForgeAppTemplate. Define observation exchange separately from the physical warehouse. Keep notes and evidence at independent grains. Begin with synthetic SQLite reference data; design local persistent and PostgreSQL team profiles before adding production ingestion.

Alternatives: separate front/back repositories increase coordination cost; immediate microservices introduce operational complexity before boundaries are validated; one untyped health-data table loses units, lineage and evidentiary distinctions.

Consequences: teams coordinate through versioned contracts, RFCs and ownership rather than sharing production databases. Current demo cannot establish team security or clinical fitness. Its daily metrics and narrow vocabulary are examples, not a universal body ontology.
