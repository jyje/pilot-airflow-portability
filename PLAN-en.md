# Plan

Compare Airflow and Argo Workflows as described in the [goal](GOAL-en.md). Each
stage is one pull request.

## Fairness rules

- Run both engines on the external Kubernetes cluster with one Pod per task.
  Airflow uses `KubernetesExecutor`. kind is the local reproduction environment.
- Use the same input, workload code, image, resource requests, and parallelism
  limit for both engines.
- Alternate the engines within a series so both see similar cluster load.
- Collect 20 first-attempt runs per basic experiment and engine. Archive failed
  and retried runs separately with the reason. Keep slow successful runs.

## Stages

- [x] Stage 1. Tag the Airflow phase, split the repository by engine, and
  redefine the goal and plan.
- [ ] Stage 2. Run the baseline end to end on both engines. Confirm that Hera 7
  works with the deployed Argo Workflows version. Revisit the scope if this
  stage is blocked.
- [ ] Stage 3. Port the reconciliation loop, TypeScript settlement, and
  mixed-language chain to Argo Workflows and measure all four basics.
- [ ] Stage 4. Add the applied experiments in order: on-demand pipeline,
  failure recovery, large data, wide fan-out, and operations.
- [ ] Stage 5. Write the selection guide from the measured results.

Python DAGs map to Hera and the YAML DAG maps to Argo YAML. Shared workload code
goes to `src/workloads/` and Argo definitions to `src/engines/argo/` in stage 2.

## Cluster conditions

Checked in the [cluster repository](https://github.com/jyje/cluster) on
2026-12-26. The live cluster has not been queried.

- Airflow has been disabled since 2026-12-04
  ([cluster PR #503](https://github.com/jyje/cluster/pull/503)). Stage 2 needs it
  enabled again.
- Argo Workflows is deployed from chart `2.0.23` and runs workflows in the
  `workflow-01` namespace. The server accepts single sign-on only, so scripts
  need an approved way to submit.
- Argo allows 2 Pods per workflow and 10 Pods in the namespace, and its
  [runbook](https://github.com/jyje/cluster/blob/main/docs/operations/argo-workflows.md)
  advises against high volume workflows. Agree on limits before the repeated
  series and the wide fan-out experiment.
- Airflow git-sync reads `src/dags` on `main`. Keep the baseline copy there until
  the cluster setting points to `src/engines/airflow`, then delete the copy.

## Completed: Airflow portability

- [x] Run the four experiments in all three required environments and record
  the results and execution isolation.
- [x] Reconcile all 12 run IDs with the recorded CLI evidence.
  [Verification matrix](docs/airflow/results-en.md#verification-matrix)
- [x] Query the three current baseline run IDs in Jupyter and record the
  passing verdict and observed durations. [Jupyter results](docs/airflow/results-en.md#jupyter-baseline-comparison)
- [x] Run the baseline five times per environment with fixed inputs, verify each
  run in Jupyter, and record the observed distribution and infrastructure context. [Five-run results](docs/airflow/results-en.md#five-run-baseline-comparison)
- [x] Repeat reconciliation, TypeScript settlement, and the mixed-language chain
  five times per environment. Record each verification and publish one chart per workflow.
  [Repeated workflow results](docs/airflow/results-en.md#five-run-workflow-comparisons)
- [x] Apply the E03 Node.js startup timeout through GitOps and rerun only
  TypeScript settlement five times. [Cluster PR #426](https://github.com/jyje/cluster/pull/426) ·
  [E03 retest](docs/airflow/results-en.md#e03-retest-after-the-nodejs-timeout-change)
- [x] Audit task attempts, archive runs with errors, and replenish each
  timing series to five clean samples. Regenerate the comparison charts.
- [x] Collect 50 first-attempt reconciliation runs in each of E01, E02, and
  E03. Report the dedicated series with spread, mean uncertainty, and exclusions.

[Verification matrix](README-en.md#verification-matrix) ·
[Run evidence (English)](docs/airflow/results-en.md) ·
[실행 근거 (한국어)](docs/airflow/results-ko.md)
