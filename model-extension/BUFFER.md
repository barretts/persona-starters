# Recovery during the five-model extension

The recovery process preserved completed observations and required the collector to check each checkpoint before resuming. It did not expand the design. Collection is complete and the monitoring schedule has ended.

## Health check

Check the most recent entries in the append-only calls.jsonl, the active collector log, status.json, missing-text.json and pace.json. Verify the process command and both lock files. The files themselves persist, check whether their exclusive locks are held. Checkpoint counters update in batches. Avoid relying only on Progress.md. A rate-limit pause or offline replay can be healthy. Do not restart an active collector on the basis of a single stale timestamp.

Recovery checked for a second live worker, validated the checkpoint and retained all delivered replies. The last recovery entry point was the Mini timeout wrapper.


On completion the collector verified the schedule, the records of manual compactions and the separation of development and main results. The original checks describe the private source files. See the public verification instructions at the repository root.
