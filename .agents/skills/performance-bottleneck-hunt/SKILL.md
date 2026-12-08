---
name: performance-bottleneck-hunt
description: "Identify and fix real performance bottlenecks via measurement before optimizing, targeting O(n^2) loops, N+1 queries, redundant I/O, and unbounded memory allocations. Use when investigating slow endpoints, high CPU/memory usage, or scaling limits."
---

# Performance & Bottleneck Hunt

Measure first, fix the actual bottleneck, and prove the speedup.

## Workflow

1. **Measure Before Guessing**: Time or profile the slow path with realistic input sizes (`N=1k..100k`) so you optimize the real hotspot, not cold micro-details.
2. **Scan For The Big Five**:
   - **Accidental $O(n^2)$**: Linear `.includes()` / `in list` inside loops (replace with `Set`/`dict` lookup).
   - **N+1 Queries / I/O**: DB queries or HTTP/file calls inside loops (batch, join, or prefetch).
   - **Unbounded Memory**: Loading entire large files or tables into RAM (stream or paginate).
   - **Repeated Expensive Work**: Re-compiling regexes, re-parsing configs, or recomputing pure values in hot loops.
   - **Missing Indexes / Caching**: Full table scans on filtered/sorted columns.
3. **Verify Correctness & Benchmark After**: Confirm identical outputs and compare before/after timings or allocations.
