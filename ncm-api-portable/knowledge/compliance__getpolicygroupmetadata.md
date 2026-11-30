# Get Policy Group Metadata — NCM REST API

- Category: Compliance
- Endpoint: getPolicyGroupMetaData
- Method: GET
- Path: /api/json/ncmcompliance/getPolicyGroupMetaData
- Anchor: getpolicygroupmetadata
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getpolicygroupmetadata

## Description

Returns policy group metadata which includes violation count and percentage of policies, devices, critical policies and critical devices

## Example URL

```
http://localhost:8060/api/json/ncmcompliance/getPolicyGroupMetaData?apiKey=********&POLICY_STANDARD=CUSTOM
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| POLICY_STANDARD | - | yes | Indicates the policy standard |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
    "noOfPoliciesViolated": 1,
    "noOfCriticalPoliciesViolatedPercent": 100,
    "noOfCriticalDevicesViolatedPercent": 100,
    "noOfCriticalPoliciesViolated": 1,
    "noOfDevicesViolated": 1,
    "noOfDevicesViolatedPercent": 100,
    "noOfCriticalDevicesViolated": 1,
    "message": "Policy group meta data successfully retrieved",
    "noOfPoliciesViolatedPercent": 100,
    "isSuccess": true
}
```
