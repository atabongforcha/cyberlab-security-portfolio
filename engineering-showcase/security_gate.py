"""Read-only, narrowly scoped reference policies for synthetic cloud plans and AI tool requests.

The evaluator does not call cloud APIs or enforce runtime controls. Never share real
Terraform plan JSON: it can contain sensitive values.
"""
from __future__ import annotations
import argparse
import json
from pathlib import Path

PROFILES = {
    "aws": {
        "aws_s3_bucket.evidence": "aws_s3_bucket",
        "aws_s3_bucket_public_access_block.evidence": "aws_s3_bucket_public_access_block",
        "aws_s3_bucket_server_side_encryption_configuration.evidence": "aws_s3_bucket_server_side_encryption_configuration",
        "aws_s3_bucket_versioning.evidence": "aws_s3_bucket_versioning",
    },
    "azure": {"azurerm_storage_account.evidence": "azurerm_storage_account"},
}

def at(value, *path):
    """Read a nested field; missing or unknown fields never silently pass."""
    for key in path:
        if isinstance(value, dict) and key in value:
            value = value[key]
        elif isinstance(value, list) and type(key) is int and 0 <= key < len(value):
            value = value[key]
        else:
            return None
    return value

def evaluate_plan(plan: object, profile: str) -> list[str]:
    if profile not in PROFILES:
        return ["Unknown policy profile"]
    if not isinstance(plan, dict) or not isinstance(plan.get("resource_changes"), list):
        return ["Invalid plan: resource_changes must be a list"]
    failures = []
    records = {}
    for item in plan["resource_changes"]:
        if not isinstance(item, dict) or not isinstance(item.get("address"), str):
            failures.append("Malformed resource change")
            continue
        address = item["address"]
        if address in records:
            failures.append(f"Duplicate resource address: {address}")
        records[address] = item
    def require(address, label, condition):
        if condition is not True:
            failures.append(f"{address}: {label}")
    def resource(address, kind):
        item = records.get(address)
        if not item or item.get("type") != kind:
            failures.append(f"{address}: required resource is absent or wrong type")
            return {}
        actions = at(item, "change", "actions")
        if actions not in (["create"], ["update"], ["no-op"]):
            failures.append(f"{address}: unsupported or destructive change")
        after = at(item, "change", "after")
        if not isinstance(after, dict):
            failures.append(f"{address}: missing planned state")
            return {}
        return after
    values = {addr: resource(addr, kind) for addr, kind in PROFILES[profile].items()}
    if profile == "aws":
        addr = "aws_s3_bucket_public_access_block.evidence"
        for field in ("block_public_acls", "ignore_public_acls", "block_public_policy", "restrict_public_buckets"):
            require(addr, f"{field} must be true", at(values[addr], field) is True)
        addr = "aws_s3_bucket_server_side_encryption_configuration.evidence"
        require(addr, "KMS encryption required", at(values[addr], "rule", 0, "apply_server_side_encryption_by_default", 0, "sse_algorithm") == "aws:kms")
        require(addr, "KMS key identifier must be explicit (known at plan time)",
                isinstance(at(values[addr], "rule", 0, "apply_server_side_encryption_by_default", 0, "kms_master_key_id"), str)
                and bool(at(values[addr], "rule", 0, "apply_server_side_encryption_by_default", 0, "kms_master_key_id").strip()))
        addr = "aws_s3_bucket_versioning.evidence"
        require(addr, "versioning must be Enabled", at(values[addr], "versioning_configuration", 0, "status") == "Enabled")
    else:
        addr = "azurerm_storage_account.evidence"
        for field in ("public_network_access_enabled", "allow_nested_items_to_be_public", "shared_access_key_enabled"):
            require(addr, f"{field} must be false", at(values[addr], field) is False)
        require(addr, "minimum TLS 1.2 required", at(values[addr], "min_tls_version") == "TLS1_2")
        require(addr, "HTTPS-only traffic required", at(values[addr], "https_traffic_only_enabled") is True)
    return failures

ROLE_TOOLS = {
    "analyst": {"read_public_guidance", "query_synthetic_telemetry"},
    "operator": {"read_public_guidance", "query_synthetic_telemetry", "create_mock_incident"},
}
def evaluate_ai_request(request: object) -> list[str]:
    """Evaluate trusted, server-derived authorization metadata, NOT prompt text."""
    if not isinstance(request, dict):
        return ["Invalid request"]
    failures = []
    if request.get("authenticated") is not True:
        failures.append("Authentication required")
    role, tool = request.get("role"), request.get("tool")
    if not isinstance(role, str) or not isinstance(tool, str) or tool not in ROLE_TOOLS.get(role, set()):
        failures.append("Tool not authorized for role")
    if request.get("data_classification") not in ("public", "synthetic"):
        failures.append("Only public or synthetic data is permitted")
    if request.get("destination") != "approved-local-sandbox":
        failures.append("Unapproved destination")
    if request.get("untrusted_context") is not False:
        failures.append("Untrusted or unknown context must not authorize actions")
    if tool == "create_mock_incident":
        if request.get("approved") is not True or request.get("approval_operation") != tool:
            failures.append("Operation-bound approval required")
        if not isinstance(request.get("request_id"), str) or not request["request_id"] or request.get("approval_request_id") != request["request_id"]:
            failures.append("Approval must match this request")
    return failures

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("profile", choices=("aws", "azure", "ai"))
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.input.read_text(encoding="utf-8"))
        failures = evaluate_ai_request(data) if args.profile == "ai" else evaluate_plan(data, args.profile)
    except (OSError, UnicodeError, ValueError) as error:
        failures = [f"Invalid input ({type(error).__name__})"]
    print(json.dumps({"profile": args.profile, "decision": "deny" if failures else "pass-reference-policy", "violations": failures}, indent=2))
    return 1 if failures else 0

if __name__ == "__main__":
    raise SystemExit(main())
