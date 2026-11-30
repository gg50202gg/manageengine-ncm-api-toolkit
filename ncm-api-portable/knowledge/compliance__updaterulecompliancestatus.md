# Update Rule Compliance Status — NCM REST API

- Category: Compliance
- Endpoint: updateRuleComplianceStatus
- Method: POST
- Path: /api/json/ncmcompliance/updateRuleComplianceStatus
- Anchor: updaterulecompliancestatus
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#updaterulecompliancestatus

## Description

Allows to manually update the compliance status for specific resource of a rule of a policy

## Example URL

```
http://localhost:8060/api/json/ncmcompliance/updateRuleComplianceStatus?apiKey=********&POLICY_ID=301&RULE_ID=901&RESOURCE_ID=8&STATUS=COMPLIANT
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| POLICY_ID | long | yes | Unique identifier of the policy |
| RULE_ID | long | yes | Unique identifier of the rule |
| RESOURCE_ID | long | yes | Unique identifier of the device |
| STATUS | - | yes | Indicates new status to update to |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{"statusMsg":"Rule compliance status updated successfully","isSuccess":true}
```
