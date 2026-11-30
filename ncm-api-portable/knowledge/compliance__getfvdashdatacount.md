# Get FV Dash Data Count — NCM REST API

- Category: Compliance
- Endpoint: getFirmVulDashDataCount
- Method: GET
- Path: /api/json/ncmcompliance/getFirmVulDashDataCount
- Anchor: getfvdashdatacount
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getfvdashdatacount

## Description

Returns summary counts for the firmware vulnerability dashboard, including:
- Total number of affected devices
- Total number of exploitable vulnerabilities
- Total number of known vulnerabilities

## Example URL

```
http://localhost:8060/api/json/ncmcompliance/getFirmVulDashDataCount?apiKey=********
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{"deviceCount":3,"exploitCount":2,"vulerabilityCount":426}
```
