# Run Compliance Check — NCM REST API

- Category: Compliance
- Endpoint: exeComplianceCheck
- Method: POST
- Path: /api/json/v2/ncmcompliance/exeComplianceCheck
- Anchor: runcompliancecheck
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#runcompliancecheck

## Description

Executes compliance check for the given policy id, rule group id, rule id, resource id and device group id

## Example URL

```
http://localhost:8060/api/json/v2/ncmcompliance/exeComplianceCheck?apiKey=********&COMPRULE_ID=[101,102]&COMPPOLICY_IDS=[201]&COMP_RULE_GROUP_IDS=[301]&RESOURCEID=[305,309]
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| COMPRULE_ID | JSONArray | No | Unique identifier of the rules |
| COMPPOLICY_IDS | JSONArray | No | Unique identifier of the policies |
| COMP_RULE_GROUP_IDS | JSONArray | No | Unique identifier of the rule groups |
| RESOURCEID | JSONArray | No | Unique identifier of the devices |
| DEVICE_GROUP_ID | long | No | Unique identifier of the device group |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
    "statusMsg": "Compliance Check operation is in progress. Refresh the page after sometime",
    "isEmpty": false,
    "isPartial": false,
    "isSuccess": true
}
```
