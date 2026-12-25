# Goal

Compare Apache Airflow and Argo Workflows on the same Kubernetes cluster, first
on four basic experiments and then on five applied ones. Finish with a guide
that says which engine fits which kind of work.

Both engines use the same inputs, workload code, container images, and nodes. A
result passes when the final values match. Record the number of Pods separately,
since the engines can split the same work differently.

The main measure is orchestration overhead: run duration minus the time spent
in the workload. Report medians and interquartile ranges with the infrastructure
context. Track progress in the [plan](PLAN-en.md) and the
[comparison status](README-en.md#comparison-status).

The first phase verified Airflow DAG portability across three environments.
Its evidence stays in [docs/airflow](docs/airflow/results-en.md).
