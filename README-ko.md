<div align="center">

# jyje/pilot-workflows

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/apache/airflow-site/main/landing-pages/site/static/images/airflow-logo-dark.svg">
  <img width="220" src="https://raw.githubusercontent.com/apache/airflow-site/main/landing-pages/site/static/images/airflow-logo.svg" alt="Apache Airflow">
</picture>
&nbsp;+&nbsp;
<img height="96" src="https://raw.githubusercontent.com/cncf/artwork/main/projects/argo/icon/color/argo-icon-color.svg" alt="Argo Workflows">

🚀 워크플로우 엔진 Apache Airflow와 Argo Workflows를 기초부터 응용까지 비교하는 파일럿 프로젝트입니다.

[English](README-en.md) / [한국어](README-ko.md)

</div>

## 시작하기

- [목표](GOAL-en.md)와 [진행 계획](PLAN-en.md)에서 비교 범위, 공정성 기준, 진행 상황을 확인합니다.
- [Airflow DAG](src/engines/airflow/)와 [실험 스크립트](src/scripts/experiment.py).
- [Airflow 배포·검증 가이드](docs/airflow/operations-ko.md)와 [검증 결과](docs/airflow/results-ko.md).

## 비교 현황

두 엔진 모두 같은 Kubernetes 클러스터에서 같은 입력을 태스크마다 Pod 하나로 실행합니다. 최종 결과값이 일치하면 통과입니다.

### 기초

| 실험 | 비교할 것 | Airflow | Argo Workflows |
| --- | --- | --- | --- |
| 기준 DAG | 값 전달, 병렬 분할과 집계 | 통과 | 예정 |
| 회귀형 정산 | 조건을 만족할 때까지 반복 | 통과 | 예정 |
| TypeScript 정산 | 조건 분기와 건너뛰기 | 통과 | 예정 |
| 다중언어 순차 DAG | 언어별 런타임 | 통과 | 예정 |

Airflow 열은 기존 E03 실행 기록입니다. 두 엔진을 나란히 측정하는 작업은 아직 시작하지 않았습니다.

### 응용

| 실험 | 비교할 것 | Airflow | Argo Workflows |
| --- | --- | --- | --- |
| 즉석 파이프라인 | 요청마다 새 정의를 제출 | 예정 | 예정 |
| 장애 복구 | Pod가 죽은 뒤 이어서 실행 | 예정 | 예정 |
| 대용량 전달 | 태스크 사이의 파일 전달 | 예정 | 예정 |
| 대량 병렬 | 제한 안에서 많은 태스크를 병렬 실행 | 예정 | 예정 |
| 운영 흐름 | 스케줄, 과거분 재실행, 승인 | 예정 | 예정 |

## Airflow 이식성 검증 결과

첫 단계에서는 같은 Airflow DAG를 세 환경에서 실행했습니다. 당시 저장소는
[`airflow-portability-v1`](https://github.com/jyje/pilot-airflow-portability/tree/airflow-portability-v1) 태그로 보존했습니다.
[E03 태스크 Pod의 노드 배치](docs/airflow/e03-node-placement-ko.md)와 [비교 노트북](src/notebooks/01-compare-airflow.ipynb)도 참고하세요.

### 실행 시나리오

| 시나리오 | 작업 환경 | Executor | Operator (TaskFlow) |
| --- | --- | --- | --- |
| [E01](deploy/local/run.sh) | 로컬 Docker, 태스크 프로세스 | [`LocalExecutor`](https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/executor/local.html) | `PythonOperator(@task)` |
| [E02](deploy/local/run-docker-task.sh) | 단일 Docker 호스트, 태스크별 임시 컨테이너 | `LocalExecutor` | [`DockerOperator(@task.docker)`](https://airflow.apache.org/docs/apache-airflow-providers-docker/stable/_api/airflow/providers/docker/operators/docker/index.html) |
| [E03](src/scripts/experiment.py) | 외부 Kubernetes의 기존 Airflow, 태스크별 Pod | [`KubernetesExecutor`](https://airflow.apache.org/docs/apache-airflow-providers-cncf-kubernetes/stable/kubernetes_executor.html) | `PythonOperator(@task)` |

Operator는 기준 DAG의 예시입니다. [kind + Helm](deploy/kind/)은 검증 표 외의 선택 재현 환경입니다.

### 실험별 검증 현황

네 실험을 각 환경에서 한 번씩 수행합니다. 실행 ID, 각 태스크의 기대 상태, 결과값, 실행 격리 단위를 기록하면 완료입니다.

| 실험 | 기대 결과 | E01 | E02 | E03 |
| --- | --- | --- | --- | --- |
| 기준 DAG | 세 태스크 성공, 합계 `333283335000` | 완료 | 완료 | 완료 |
| 회귀형 정산 | `23 → 15 → 7 → 0`, 3회 반복 | 완료 | 완료 | 완료 |
| TypeScript 정산 | 순액 `220`, 게시·감사 성공, 격리 분기 스킵 | 완료 | 완료 | 재시도 후 완료 |
| 다중언어 순차 DAG | 태스크 9개와 XCom 값 9개 일치 | 완료 | 완료 | 재시도 후 완료 |

실험과 환경을 조합한 12개 검증이 모두 완료됐습니다.

[검증 결과와 실행 근거](docs/airflow/results-ko.md)

[실행기와 격리 방식 가이드](docs/airflow/executors-ko.md)
