# Production Deployment Workflow

## Release Build

1. Run Python, frontend, policy, and manifest checks.
2. Build API and frontend images with pinned dependencies.
3. Produce SBOM and CBOM artifacts for each image.
4. Sign images and Helm charts.
5. Export an air-gap bundle with `scripts/linux/airgap-bundle.sh`.
6. Verify signatures and checksums in the receiving environment.

## Kubernetes Install

Apply base isolation:

```bash
kubectl apply -f deployments/kubernetes/namespaces.yaml
kubectl apply -f deployments/kubernetes/rbac.yaml
kubectl apply -f deployments/kubernetes/network-policies.yaml
```

Create real secrets from the offline secrets ceremony. Do not apply
`secrets.template.yaml` as-is.

Install data and observability services:

```bash
kubectl apply -f deployments/kubernetes/data-services.yaml
kubectl apply -f deployments/kubernetes/platform-services.yaml
kubectl apply -f deployments/kubernetes/observability-services.yaml
```

Install the API with Helm:

```bash
helm upgrade --install pqc-platform deployments/helm/pqc-platform \
  --namespace pqc-control \
  --values deployments/helm/pqc-platform/values.yaml
```

## Rollback

Rollback restores the prior desired state through Helm and workflow state:

```bash
helm rollback pqc-platform --namespace pqc-control
```

Platform rollback workflows must also restore the versioned provider profile,
TLS profile, policy bundle hash, and event offsets captured with the change set.

