# Get Rule Group Metadata — NCM REST API

- Category: Compliance
- Endpoint: getRuleGroupMetaData
- Method: GET
- Path: /api/json/ncmcompliance/getRuleGroupMetaData
- Anchor: getrulegroupmetadata
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getrulegroupmetadata

## Description

Returns rule group metadata which includes violation count and percentage of rules, devices, critical rules and critical devices

## Example URL

```
http://localhost:8060/api/json/ncmcompliance/getRuleGroupMetaData?apiKey=********&POLICY_ID=102&RULE_GROUP_ID=105
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| POLICY_ID | long | yes | Unique identifier of the policy |
| RULE_GROUP_ID | long | yes | Unique identifier of the rule group |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
    "noOfCriticalRulesViolatedPercent": 100,
    "noOfCriticalDevicesViolatedPercent": 100,
    "noOfDevicesViolated": 1,
    "noOfRulesViolatedPercent": 100,
    "noOfRulesViolated": 1,
    "noOfDevicesViolatedPercent": 100,
    "noOfCriticalDevicesViolated": 1,
    "message": "Rule group meta data successfully retrieved",
    "noOfCriticalRulesViolated": 1,
    "isSuccess": true
}
```
