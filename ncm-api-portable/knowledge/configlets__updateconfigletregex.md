# Update Configlet Regex — NCM REST API

- Category: Configlets
- Endpoint: addNCMRegex
- Method: POST
- Path: /api/json/ncmconfiglets/addNCMRegex
- Anchor: updateconfigletregex
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/configlets.html#updateconfigletregex

## Description

Updated the existing regex which is used for input validation on programmable configlet's parameters.

## Example URL

```
http://localhost:8060/api/json/ncmconfiglets/addNCMRegex?regexId=301&apiKey=********&displayname=Port%20Validation&value=^[0-9]{1,5}$&description=Validates%20port%20range%201-65535
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| displayname | - | yes | Display name of the regex. |
| value | - | yes | Regex pattern to be added. |
| description | - | No | Comment on purpose/usage of the regex |
| regexId | long | No | Unique Id of the regex. Mandatory when updated an existing regex |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
    "statusMsg": "NCM regex updated successfully",
    "regexId": 1,
    "isSuccess": true
  }
```
