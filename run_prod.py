#!/usr/bin/env python3
"""
Production runner for Survey Constructor.
Usage: python run_prod.py
"""
import os
import multiprocessing

# Production settings
os.environ.setdefault("DB_POOL_SIZE", "30")
os.environ.setdefault("DB_MAX_OVERFLOW", "50")
os.environ.setdefault("DB_ALLOW_SQLITE_FALLBACK", "false")
os.environ.setdefault("DB_ECHO", "false")
os.environ.setdefault("SESSION_HTTPS_ONLY", "true")
os.environ.setdefault("SEED_DEFAULTS", "false")

# Calculate optimal workers: 2-4 per CPU core
workers = min(4, multiprocessing.cpu_count() * 2)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        workers=workers,
        loop="uvloop",
        http="httptools",
        access_log=False,
    )
