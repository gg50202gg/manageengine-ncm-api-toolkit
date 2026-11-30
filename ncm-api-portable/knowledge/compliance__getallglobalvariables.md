# Get All Global Variables — NCM REST API

- Category: Compliance
- Endpoint: getGlobalVariables
- Method: GET
- Path: /api/json/ncmcompliance/getGlobalVariables
- Anchor: getallglobalvariables
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getallglobalvariables

## Description

Returns a list of all global variables

## Example URL

```
http://localhost:8060/api/json/ncmcompliance/getGlobalVariables?apiKey=********
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
  "globalVariables": [
    {
      "variableType": "USER_INPUT",
      "displayName": "",
      "name": "$globalVariable",
      "isGlobal": true,
      "description": "",
      "id": 1763532658567579,
      "value": "S+",
      "isUsed": true
    }
  ],
  "isSuccess": true
}
```
