# ☸️ K8s Cost Analyzer

Shift-Left FinOps. This tool parses your Kubernetes `Deployment` and `Pod` YAML manifests, extracting CPU/Memory `requests` and `limits`, and immediately translates them into estimated monthly AWS/GCP costs.

## 🚀 Usage
```bash
python3 analyzer.py deployment.yaml
```

Stop deploying over-provisioned microservices and catch massive cloud bills during the CI/CD pipeline, not at the end of the month.
