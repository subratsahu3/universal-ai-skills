---
name: ddos-availability-defense
description: "Protect service uptime and availability against traffic spikes and resource-exhaustion attacks using edge caching, timeouts, connection caps, and graceful degradation. Use when hardening public services."
---

# Availability & DoS Resilience

Keep core services responsive even when flooded by abnormal traffic or heavy malformed requests.

## Defensive Controls

1. **Edge Protection & Caching**: Terminate public traffic behind a CDN/WAF with DDoS mitigation and serve cacheable responses from the edge.
2. **Strict Budgets & Timeouts**: Enforce request body size limits, header timeouts, read/write timeouts, regex complexity caps (avoid ReDoS), and DB statement timeouts.
3. **Shed Load Gracefully**: Apply concurrency limits, queue depth caps, and circuit breakers so heavy endpoints fail fast with `503` instead of crashing the whole cluster.
4. **Isolate Heavy Work**: Move exports, video/image processing, and batch jobs off request-serving web threads into bounded async queues.
