# Get All Compliance Policy Names — NCM REST API

- Category: Compliance
- Endpoint: getAllPolicyNames
- Method: GET
- Path: /api/json/ncmcompliance/getAllPolicyNames
- Anchor: getallcompliancepolicynames
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getallcompliancepolicynames

## Description

Returns a list of all available policies

## Example URL

```
http://localhost:8060/api/json/ncmcompliance/getAllPolicyNames?apiKey=********
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{"policies":[{"name":"Test policy","id":301}],"isSuccess":true}
```
