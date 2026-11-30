# Get Rule Metadata — NCM REST API

- Category: Compliance
- Endpoint: getRuleMetaData
- Method: GET
- Path: /api/json/ncmcompliance/getRuleMetaData
- Anchor: getrulemetadata
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getrulemetadata

## Description

Returns rule metadata which includes compliant, violation count and percentage of devices and successful, pending count and percentage of remediations

## Example URL

```
http://localhost:8060/api/json/ncmcompliance/getRuleMetaData?apiKey=********&POLICY_ID=201&RULE_GROUP_ID=301&RULE_ID=601
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| POLICY_ID | long | yes | Unique identifier of the policy |
| RULE_GROUP_ID | long | yes | Unique identifier of the rule group |
| RULE_ID | long | yes | Unique identifier of the rule |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
    "noOfDevicesCompliant": 0,
    "noOfPendingRemediation": 0,
    "noOfDevicesCompliantPercent": 0,
    "noOfDevicesViolated": 1,
    "noOfDevicesViolatedPercent": 100,
    "message": "Rule meta data successfully retrieved",
    "noOfSuccessfulRemediationPercent": 0,
    "noOfPendingRemediationPercent": 0,
    "noOfSuccessfulRemediation": 0,
    "isSuccess": true
}
```
