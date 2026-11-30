# Associate Policies — NCM REST API

- Category: Compliance
- Endpoint: exeAssociatePolicies
- Method: POST
- Path: /api/json/v2/ncmcompliance/exeAssociatePolicies
- Anchor: associatepolicies
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#associatepolicies

## Description

Allows to associate a device or device group to the selected policies

## Example URL

```
http://localhost:8060/api/json/v2/ncmcompliance/exeAssociatePolicies?apiKey=********&ASSIGNED_POLICIES=[301,302]&RESOURCEID=8
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| ASSIGNED_POLICIES | JSONArray | No | Unique identifier of the policies |
| RESOURCEID | long | No | Unique identifier of the device |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
    "statusMsg": "Selected policies associated to the device successfully.",
    "isSuccess": true
  }
```
