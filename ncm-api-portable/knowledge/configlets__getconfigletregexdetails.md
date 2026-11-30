# Get Configlet Regex Details — NCM REST API

- Category: Configlets
- Endpoint: ncmRegexPrerender
- Method: GET
- Path: /api/json/ncmconfiglets/ncmRegexPrerender
- Anchor: getconfigletregexdetails
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/configlets.html#getconfigletregexdetails

## Description

Fetches pre-render details of a specific regex. Used before editing for preview

## Example URL

```
http://localhost:8060/api/json/ncmconfiglets/ncmRegexPrerender?regexId=301&apiKey=********
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| regexId | long | No | ID of the regex entry. |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
  "displayname": "Checksum",
  "description": "Regex to validate checksum input",
  "value": "^[a-fA-F0-9]{32}$",
  "isSuccess": true
}
```
