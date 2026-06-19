# Task Blueprint: RabbitMQ dead-letter loop

Source spec number: 019
Category: Distributed Services And DevOps

## Failure Design

Failed messages are endlessly requeued instead of routed to DLQ after max attempts. Verifier publishes poison messages and checks queue depths.

## Implementation Notes

Create a realistic broken environment for this spec. The initial state must fail the verifier, while a reference solution must pass three consecutive runs.

## Verifier Direction

Use deterministic assertions against final behavior or final artifacts. Do not check for a specific patch unless implementation structure makes that unavoidable.
