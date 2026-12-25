<div align="center">

# jyje/pilot-workflows

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/apache/airflow-site/main/landing-pages/site/static/images/airflow-logo-dark.svg">
  <img width="220" src="https://raw.githubusercontent.com/apache/airflow-site/main/landing-pages/site/static/images/airflow-logo.svg" alt="Apache Airflow">
</picture>
&nbsp;+&nbsp;
<img height="96" src="https://raw.githubusercontent.com/cncf/artwork/main/projects/argo/icon/color/argo-icon-color.svg" alt="Argo Workflows">

🚀 A pilot project to compare workflow engines, Apache Airflow and Argo Workflows, from the basics to applied cases.

[English](README-en.md) / [한국어](README-ko.md)

</div>

## Start here

- [Goal](GOAL-en.md) and [plan](PLAN-en.md) for the comparison scope, fairness rules, and progress.
- [Airflow DAGs](src/engines/airflow/) and the [experiment script](src/scripts/experiment.py).
- [Airflow deployment and verification guide](docs/airflow/operations-en.md) and [results](docs/airflow/results-en.md).

## Comparison status

Both engines run the same input on the same Kubernetes cluster, one Pod per task.
A result passes when the final values match.

### Basics

| Experiment | What it compares | Airflow | Argo Workflows |
| --- | --- | --- | --- |
| Baseline | Passing values, fan-out and fan-in | Pass | Planned |
| Reconciliation loop | Repeating until a condition holds | Pass | Planned |
| TypeScript settlement | Branching and skipped tasks | Pass | Planned |
| Mixed-language chain | One runtime per language | Pass | Planned |

The Airflow column refers to the recorded E03 runs. The side-by-side measurement has not started.

### Applied

| Experiment | What it compares | Airflow | Argo Workflows |
| --- | --- | --- | --- |
| On-demand pipeline | Submitting a new definition per request | Planned | Planned |
| Failure recovery | Resuming after a Pod is killed | Planned | Planned |
| Large data | Passing files between tasks | Planned | Planned |
| Wide fan-out | Many parallel tasks under a limit | Planned | Planned |
| Operations | Schedules, backfills, and approvals | Planned | Planned |

## Airflow portability results

The first phase ran one set of Airflow DAGs in three environments. The repository at that point is tagged
[`airflow-portability-v1`](https://github.com/jyje/pilot-airflow-portability/tree/airflow-portability-v1).
See also the [E03 task Pod placement](docs/airflow/e03-node-placement-en.md) and the [comparison notebook](src/notebooks/01-compare-airflow.ipynb).

### Execution scenarios

| Scenario | Work environment | Executor | Operator (TaskFlow) |
| --- | --- | --- | --- |
| [E01](deploy/local/run.sh) | Local Docker, task subprocess | [`LocalExecutor`](https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/executor/local.html) | `PythonOperator(@task)` |
| [E02](deploy/local/run-docker-task.sh) | Single Docker host, temporary container per task | `LocalExecutor` | [`DockerOperator(@task.docker)`](https://airflow.apache.org/docs/apache-airflow-providers-docker/stable/_api/airflow/providers/docker/operators/docker/index.html) |
| [E03](src/scripts/experiment.py) | Existing Airflow on external Kubernetes, Pod per task | [`KubernetesExecutor`](https://airflow.apache.org/docs/apache-airflow-providers-cncf-kubernetes/stable/kubernetes_executor.html) | `PythonOperator(@task)` |

Operator examples describe the baseline. [kind with Helm](deploy/kind/) is an optional reproduction environment outside the verification matrix.

### Verification matrix

Run each of the four experiments once in each environment. A pass records the run ID, every expected task outcome, the result, and execution isolation.

| Experiment | Expected result | E01 | E02 | E03 |
| --- | --- | --- | --- | --- |
| Baseline | All three tasks succeed, total `333283335000` | Pass | Pass | Pass |
| Reconciliation loop | `23 → 15 → 7 → 0`, three iterations | Pass | Pass | Pass |
| TypeScript settlement | Net `220`, publish and audit succeed, quarantine skips | Pass | Pass | Pass after retry |
| Mixed-language chain | All nine tasks and XCom values match | Pass | Pass | Pass after retry |

All twelve experiment and environment combinations passed.

[Verification results and run evidence](docs/airflow/results-en.md)

[Executor and isolation guide](docs/airflow/executors-en.md)
