# Associate Policies and Run Compliance Check — NCM REST API

- Category: Compliance
- Endpoint: exeAssociatePolicies
- Method: POST
- Path: /api/json/v2/ncmcompliance/exeAssociatePolicies
- Anchor: associatepoliciesandruncompliancecheck
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#associatepoliciesandruncompliancecheck

## Description

Allows to associate a device or device group to the selected policies

## Example URL

```
http://localhost:8060/api/json/v2/ncmcompliance/exeAssociatePolicies?apiKey=********&ASSIGNED_POLICIES=[301,302]&DG_ID=8&RUNCOMPCHECK_STATUS=true
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| ASSIGNED_POLICIES | JSONArray | No | Unique identifier of the policies |
| DG_ID | long | No | Unique identifier of the device group |
| RUNCOMPCHECK_STATUS | boolean | No | Boolean value to run compliance check |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
    "statusMsg": "Selected policies associated to the device group successfully. Compliance check operation is in progress.", 
    "isSuccess": true 
}
```
