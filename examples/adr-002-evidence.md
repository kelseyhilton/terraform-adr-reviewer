# ADR-002: Extract an independently scaling service
Status: Proposed. All evidence is fictional.

## Context
Four product teams share a monolith. Load testing shows image processing consumes 80% of compute during peak traffic and causes unrelated requests to exceed their latency objective. A prototype isolated worker meets the latency objective at 30% lower projected compute cost. Two engineers have experience operating the worker platform; monitoring, incident ownership and rollback procedures have been rehearsed in staging.

## Decision
Extract only image processing behind a queue, with a staged traffic rollout and a fallback to the existing implementation.

## Alternatives
Scale the entire monolith; optimize the existing image pipeline; extract the worker. Profiling found limited optimization opportunities in the existing library. Whole-monolith scaling met latency goals but cost more in the test.

## Consequences
New queue failure modes, deployment and observability overhead, eventual consistency. Cost estimates exclude additional on-call time. Reassess after a 30-day pilot.
