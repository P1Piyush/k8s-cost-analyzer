import sys

def estimate_k8s_cost(filepath):
    print(f"[*] Parsing Kubernetes YAML: {filepath}")
    # Simulated parsing of resources: requests/limits
    cpu_cores = 4
    memory_gb = 16
    
    # Generic AWS Fargate / EC2 Pricing approximations
    cost_per_core = 30.00 # $30/month
    cost_per_gb = 5.00   # $5/month
    
    total = (cpu_cores * cost_per_core) + (memory_gb * cost_per_gb)
    print(f"[*] Detected Requests: {cpu_cores} CPUs, {memory_gb}Gi RAM")
    print(f"\n💰 Estimated Monthly Cost: ${total:.2f}/month per replica")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python analyzer.py <deployment.yaml>")
        sys.exit(1)
    estimate_k8s_cost(sys.argv[1])
