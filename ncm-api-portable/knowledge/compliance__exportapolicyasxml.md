# Export a Policy as XML — NCM REST API

- Category: Compliance
- Endpoint: exportPolicy
- Method: POST
- Path: /api/json/ncmcompliance/exportPolicy
- Anchor: exportapolicyasxml
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#exportapolicyasxml

## Description

Exports the selected policy in an XML format which can be used to import it in other servers. All the rule groups, rules and command templates will also be exported and imported.

## Example URL

```
http://localhost:8060/api/json/ncmcompliance/exportPolicy?apiKey=********&POLICY_IDS=[301,302]
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| POLICY_IDS | JSONArray | No | Unique identifier of the policies |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
""
```
