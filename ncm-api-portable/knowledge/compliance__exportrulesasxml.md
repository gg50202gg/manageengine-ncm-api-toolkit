# Export Rules as XML — NCM REST API

- Category: Compliance
- Endpoint: exportRule
- Method: POST
- Path: /api/json/ncmcompliance/exportRule
- Anchor: exportrulesasxml
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#exportrulesasxml

## Description

Exports the selected rule in an XML format which can be used to import it in other servers. All the command templates will also be exported and imported.

## Example URL

```
http://localhost:8060/api/json/ncmcompliance/exportRule?apiKey=********&RULE_IDS=[901,902]
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| RULE_IDS | JSONArray | No | Unique identifier of the rules |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
""
```
