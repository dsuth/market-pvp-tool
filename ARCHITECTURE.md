# Market PVP Tool – Requirements & Architecture

## 1. Overall Goal

Retrieve structured data from EVE Ref (https://everef.net/) to enable:

- Market analysis
- Arbitrage opportunity identification
- Item / region / system lookup

Initial constraints:
- CLI-based interface
- SQLite database
- Local JSON caching of downloaded data

---

## 2. System Overview

The system is a simple data pipeline:

EVE Ref API  
→ JSON files (local storage)  
→ Python objects (dict / list)  
→ Parsed records (tuples)  
→ SQLite database  
→ Query results (lists of tuples)

---

## 3. Module Responsibilities

### `config.py`
Holds project configuration and directory structure.

Responsible for:
- defining data paths
- ensuring required directories exist

---

### `db.py`
Handles database creation and access.

Responsible for:
- creating SQLite database
- defining schema (tables)
- providing database connections

Current tables:
- `items` → type_id → name
- `regions` → region_id → name
- `market_orders` → (future use)

---

### `downloader.py`
Handles interaction with EVE Ref and file system.

Responsible for:
- downloading JSON from EVE Ref
- saving raw data to disk
- loading JSON from disk into Python objects

Key concept:
- external data → local file → Python object

---

### `importer.py`
Transforms raw data into structured database records.

Responsible for:
- parsing JSON structures
- extracting relevant fields
- converting data into DB-ready format (tuples)
- inserting records into SQLite

Key concept:
- dict → tuple → database row

---

### `queries.py`
Provides read access to the database.

Responsible for:
- retrieving data from SQLite
- returning results as Python data structures

Key concept:
- database rows → list[tuple]

---

### `cli_main.py`
Entry point for testing and orchestration.

Responsible for:
- coordinating module calls
- running test workflows
- printing results

Future:
- will be replaced or complemented by GUI

---

## 4. Data Flow

### Region Import Pipeline

1. Download region index:
   `/regions` → list[int]

2. For each region_id:
   `/regions/{id}` → dict

3. Parse region detail:
   dict → (region_id, name)

4. Insert into database:
   tuple → SQLite row

5. Query results:
   SQLite → list[tuple[int, str]]

---

## 5. Data Shapes

### EVE Ref JSON

#### Region index

list[int]
[10000001, 10000002, 10000003]

#### Region detail
dict
{
    "region_id": 10000032,
    "name": {"en": "Sinq Laison"}
}

#### Parsed data
tuple[int, str]
(10000032, "Sinq Laison")

#### Dtabase query result
list[tuple[int, str]]
[(10000032, "Sinq Laison")]

## 6. Key Design Decisions
- Use JSON files as intermediate storage (debuggable, reusable)
- Use tuples to represent database rows
- Separate responsibilities across modules:
    - downloader = external I/O
    - importer = transformation
    - db = persistence
    - queries = retrieval

## 7. Future Work
- Bulk download optimisation (avoid repeated HTTP overhead)
- Switch to requests.Session()
- Batch DB inserts
- Add systems and items reference data
- Build market analysis layer
- Add GUI (Phase 2)
- ESI integration / personalisation


## Architecture diagram

```mermaid
flowchart TD
    A[EVE Ref API] --> B[downloader.py]
    B --> C[data/raw/*.json]
    C --> D[importer.py]
    D --> E[(SQLite database)]
    E --> F[queries.py]
    F --> G[ui/cli_main.py]

    H[config.py] --> B
    H --> D
    H --> E
    H --> G

    I[db.py] --> E
    G --> B
    G --> D
    G --> F
```

