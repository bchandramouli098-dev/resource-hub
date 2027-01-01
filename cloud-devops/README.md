# Cloud / DevOps

## In this folder (real files)
- [Docker Troubleshooting (Real Problems)](./docker-troubleshooting-real-problems.md) - practical fixes.
- [github-actions-ci-python.yml](./github-actions-ci-python.yml) - real CI workflow example (lint + tests).
- [github-actions-docker-build.yml](./github-actions-docker-build.yml) - real GitHub Actions Docker build workflow (no push/no secrets).
- [docker-compose.web-healthcheck.yml](./docker-compose.web-healthcheck.yml) - minimal compose example with healthcheck + log rotation.
- [docker_cleanup_safe.sh](./docker_cleanup_safe.sh) - safe Docker disk-usage/prune helper (dry-run by default).
- [k8s_pod_triage.sh](./k8s_pod_triage.sh) - read-only kubectl pod triage (status/describe/events/logs).
- [Makefile.devops](./Makefile.devops) - common Docker/Kubernetes command shortcuts.
- [kubernetes/troubleshooting-lab](./kubernetes/troubleshooting-lab/README.md) - real CrashLoopBackOff practice manifest + kubectl diagnosis steps.
- [pre-deploy-checklist.md](./pre-deploy-checklist.md) - practical pre-deploy / rollback / observability checklist.
- [nginx/nginx-reverse-proxy-example.conf](./nginx/nginx-reverse-proxy-example.conf) - minimal reverse proxy + health endpoint example.

## Learn (legal/free)
- kubectl Quick Reference (official) - https://kubernetes.io/docs/reference/kubectl/quick-reference/
- Debug Pods (official) - https://kubernetes.io/docs/tasks/debug/debug-application/debug-pods/
- AWS Skill Builder (free digital courses; check access label) - https://skillbuilder.aws/
- Microsoft Learn (Azure) - https://learn.microsoft.com/training/azure/
- Google Cloud Skills Boost - https://www.cloudskillsboost.google/
- Linux Foundation free courses (DevOps/SRE/Kubernetes) - https://training.linuxfoundation.org/resources/?_sft_content_type=free-course
- Google SRE Book (free, official) - https://sre.google/sre-book/table-of-contents/
- Google SRE Workbook (free, official) - https://sre.google/workbook/table-of-contents/
- Kubernetes Docs (official) - https://kubernetes.io/docs/home/
- Docker Docs (official) - https://docs.docker.com/

## Hands-on (free tiers / legal)
- AWS Free Tier (account required) - https://aws.amazon.com/free/
- Azure Free Account (account required) - https://azure.microsoft.com/free/
- Google Cloud Free Tier (account required) - https://cloud.google.com/free
- Play with Docker (free sandbox) - https://labs.play-with-docker.com/

## DevOps tools (open-source/free)
- kubectl (Kubernetes CLI) - https://kubernetes.io/docs/reference/kubectl/
- k9s (terminal UI for Kubernetes) - https://k9scli.io/
- Kubernetes debug pods (official) - https://kubernetes.io/docs/tasks/debug/debug-application/debug-pods/
- kind (local Kubernetes, open source) - https://kind.sigs.k8s.io/
- Terraform (IaC) - https://developer.hashicorp.com/terraform
- Ansible (automation/config) - https://docs.ansible.com/

## CI/CD references (official/legal)
- GitHub Actions docs - https://docs.github.com/en/actions
- GitHub Actions workflow syntax - https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax
- GitHub Actions starter workflows (open source) - https://github.com/actions/starter-workflows

## My note
When debugging deployments: check pod events/logs first (`kubectl describe`, `kubectl logs`), confirm image/tag/env vars, then roll back if needed. Keep a small Makefile for repeatable commands.


