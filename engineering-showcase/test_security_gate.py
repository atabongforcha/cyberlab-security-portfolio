"""Reproducible positive/negative reference tests; no real accounts or systems."""
import copy
import unittest
from security_gate import evaluate_plan, evaluate_ai_request

def resource(kind, after):
    return {"address": kind + ".evidence", "type": kind, "change": {"actions": ["create"], "after": after}}
AWS = {"resource_changes": [
    resource("aws_s3_bucket", {"bucket": "synthetic-example-not-deployed"}),
    resource("aws_s3_bucket_public_access_block", dict.fromkeys(
        ["block_public_acls", "ignore_public_acls", "block_public_policy", "restrict_public_buckets"], True)),
    resource("aws_s3_bucket_server_side_encryption_configuration", {"rule": [
        {"apply_server_side_encryption_by_default": [{"sse_algorithm": "aws:kms", "kms_master_key_id": "synthetic-key-id"}]}]}),
    resource("aws_s3_bucket_versioning", {"versioning_configuration": [{"status": "Enabled"}]}),
]}
AZURE = {"resource_changes": [
    resource("azurerm_storage_account", {"public_network_access_enabled": False, "allow_nested_items_to_be_public": False,
        "shared_access_key_enabled": False, "min_tls_version": "TLS1_2", "https_traffic_only_enabled": True})
]}
AI = {"authenticated": True, "role": "analyst", "tool": "query_synthetic_telemetry",
      "data_classification": "synthetic", "destination": "approved-local-sandbox", "untrusted_context": False}
class CloudPolicyTests(unittest.TestCase):
    def test_aws_compliant_fixture(self): self.assertEqual(evaluate_plan(AWS, "aws"), [])
    def test_azure_compliant_fixture(self): self.assertEqual(evaluate_plan(AZURE, "azure"), [])
    def test_absent_resource(self):
        p = copy.deepcopy(AWS); p["resource_changes"].pop(); self.assertTrue(evaluate_plan(p, "aws"))
    def test_duplicate_resource(self):
        p = copy.deepcopy(AWS); p["resource_changes"].append(p["resource_changes"][0]); self.assertTrue(evaluate_plan(p, "aws"))
    def test_invalid_resource(self): self.assertTrue(evaluate_plan({"resource_changes": [None]}, "aws"))
    def test_invalid_plan(self): self.assertTrue(evaluate_plan({}, "azure"))
    def test_unknown_profile(self): self.assertTrue(evaluate_plan(AWS, "gcp"))
    def test_public_acl(self):
        p = copy.deepcopy(AWS); p["resource_changes"][1]["change"]["after"]["block_public_acls"] = False; self.assertTrue(evaluate_plan(p, "aws"))
    def test_public_policy(self):
        p = copy.deepcopy(AWS); p["resource_changes"][1]["change"]["after"]["block_public_policy"] = False; self.assertTrue(evaluate_plan(p, "aws"))
    def test_unknown_public_block(self):
        p = copy.deepcopy(AWS); p["resource_changes"][1]["change"]["after"]["restrict_public_buckets"] = None; self.assertTrue(evaluate_plan(p, "aws"))
    def test_aws_encryption_algorithm(self):
        p = copy.deepcopy(AWS); p["resource_changes"][2]["change"]["after"]["rule"][0]["apply_server_side_encryption_by_default"][0]["sse_algorithm"] = "AES256"; self.assertTrue(evaluate_plan(p, "aws"))
    def test_missing_key(self):
        p = copy.deepcopy(AWS); p["resource_changes"][2]["change"]["after"]["rule"][0]["apply_server_side_encryption_by_default"][0].pop("kms_master_key_id"); self.assertTrue(evaluate_plan(p, "aws"))
    def test_versioning_disabled(self):
        p = copy.deepcopy(AWS); p["resource_changes"][3]["change"]["after"]["versioning_configuration"][0]["status"] = "Suspended"; self.assertTrue(evaluate_plan(p, "aws"))
    def test_destructive_action(self):
        p = copy.deepcopy(AZURE); p["resource_changes"][0]["change"]["actions"] = ["delete", "create"]; self.assertTrue(evaluate_plan(p, "azure"))
    def test_azure_public_network(self):
        p = copy.deepcopy(AZURE); p["resource_changes"][0]["change"]["after"]["public_network_access_enabled"] = True; self.assertTrue(evaluate_plan(p, "azure"))
    def test_azure_public_items(self):
        p = copy.deepcopy(AZURE); p["resource_changes"][0]["change"]["after"]["allow_nested_items_to_be_public"] = True; self.assertTrue(evaluate_plan(p, "azure"))
    def test_azure_shared_access_key(self):
        p = copy.deepcopy(AZURE); p["resource_changes"][0]["change"]["after"]["shared_access_key_enabled"] = True; self.assertTrue(evaluate_plan(p, "azure"))
    def test_azure_tls(self):
        p = copy.deepcopy(AZURE); p["resource_changes"][0]["change"]["after"]["min_tls_version"] = "TLS1_0"; self.assertTrue(evaluate_plan(p, "azure"))
    def test_azure_https(self):
        p = copy.deepcopy(AZURE); p["resource_changes"][0]["change"]["after"]["https_traffic_only_enabled"] = False; self.assertTrue(evaluate_plan(p, "azure"))
    def test_unknown_azure_field(self):
        p = copy.deepcopy(AZURE); p["resource_changes"][0]["change"]["after"].pop("shared_access_key_enabled"); self.assertTrue(evaluate_plan(p, "azure"))
class AIToolPolicyTests(unittest.TestCase):
    def test_valid_analyst(self): self.assertEqual(evaluate_ai_request(AI), [])
    def test_unauthorized(self): self.assertTrue(evaluate_ai_request(dict(AI, authenticated=False)))
    def test_unknown_role(self): self.assertTrue(evaluate_ai_request(dict(AI, role="administrator")))
    def test_unknown_tool(self): self.assertTrue(evaluate_ai_request(dict(AI, tool="arbitrary_shell")))
    def test_sensitive_data(self): self.assertTrue(evaluate_ai_request(dict(AI, data_classification="restricted")))
    def test_external_destination(self): self.assertTrue(evaluate_ai_request(dict(AI, destination="external")))
    def test_untrusted_context(self): self.assertTrue(evaluate_ai_request(dict(AI, untrusted_context=True)))
    def test_missing_context(self):
        p = dict(AI); p.pop("untrusted_context"); self.assertTrue(evaluate_ai_request(p))
    def test_analyst_write(self): self.assertTrue(evaluate_ai_request(dict(AI,tool="create_mock_incident")))
    def test_operator_no_approval(self): self.assertTrue(evaluate_ai_request(dict(AI,role="operator",tool="create_mock_incident")))
    def test_operator_with_approval(self):
        self.assertEqual(evaluate_ai_request(dict(AI,role="operator",tool="create_mock_incident",approved=True,
              request_id="mock-001",approval_request_id="mock-001",approval_operation="create_mock_incident")), [])
    def test_wrong_request_approval(self):
        self.assertTrue(evaluate_ai_request(dict(AI,role="operator",tool="create_mock_incident",approved=True,
              request_id="mock-001",approval_request_id="mock-002",approval_operation="create_mock_incident")))
    def test_wrong_operation_approval(self):
        self.assertTrue(evaluate_ai_request(dict(AI,role="operator",tool="create_mock_incident",approved=True,
              request_id="mock-001",approval_request_id="mock-001",approval_operation="other")))
if __name__ == "__main__": unittest.main(verbosity=2)
