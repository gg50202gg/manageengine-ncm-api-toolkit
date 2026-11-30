# Get Policy Metadata — NCM REST API

- Category: Compliance
- Endpoint: getPolicyMetaData
- Method: GET
- Path: /api/json/ncmcompliance/getPolicyMetaData
- Anchor: getpolicymetadata
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getpolicymetadata

## Description

Returns policy metadata which includes violation count and percentage of rules, devices, critical rules and critical devices

## Example URL

```
http://localhost:8060/api/json/ncmcompliance/getPolicyMetaData?apiKey=********&POLICY_ID=102
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| POLICY_ID | long | yes | Unique identifier of the policy |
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
    "message": "Policy meta data successfully retrieved",
    "noOfCriticalRulesViolated": 1,
    "isSuccess": true
}
```
