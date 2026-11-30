# Create Configlet Regex — NCM REST API

- Category: Configlets
- Endpoint: addNCMRegex
- Method: POST
- Path: /api/json/ncmconfiglets/addNCMRegex
- Anchor: createconfigletregex
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/configlets.html#createconfigletregex

## Description

Add a new NCM regex entry which is used for input validation on programmable configlet's parameters.

## Example URL

```
http://localhost:8060/api/json/ncmconfiglets/addNCMRegex?apiKey=********&displayname=IP%20Address%20Validation&value=^(?:[0-9]{1,3}/ ){3}[0-9]{1,3}$&description=Validates%20IPv4%20address%20inputs
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| displayname | - | yes | Display name of the regex. |
| value | - | yes | Regex pattern to be added. |
| description | - | No | Comment on purpose/usage of the regex |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
  "statusMsg": "NCM regex added successfully",
  "regexId": 301,
  "isSuccess": true
}
```
