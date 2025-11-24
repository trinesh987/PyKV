# PyKV ⚡

A lightweight, persistent Key-Value store built from scratch in Python.

PyKV implements a **Log-Structured** architecture (similar to Cassandra or RocksDB internals) to ensure high write throughput and crash recovery.

## 🚀 Features

- **Fast Writes (O(1)):** Uses an Append-Only Log (WAL) strategy.
- **Fast Reads (O(1)):** Maintains an in-memory Hash Map cache.
- **Durability:** Data persists to disk and survives process crashes.
- **Compaction:** Includes a garbage collection mechanism to remove stale data and reclaim disk space.

## 🛠️ Architecture

PyKV avoids random disk I/O by appending updates to the end of a file.

1.  **Write Path:** Update RAM -> Append to Log File.
2.  **Read Path:** Read directly from RAM.
3.  **Recovery:** On startup, the log file is replayed to rebuild the RAM state.

## 💻 Usage

```python
from main import PyKV

# Initialize the DB (Loads existing data automatically)
db = PyKV("my_data.db")

# Set Data (Persists immediately)
db["user_id"] = "12345"
db["status"] = "active"

# Get Data
print(db["user_id"])

# Compact (Clean up old logs/duplicates)
db.compact()
```
