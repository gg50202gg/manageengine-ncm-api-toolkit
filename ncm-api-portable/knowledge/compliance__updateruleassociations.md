# Update Rule Associations — NCM REST API

- Category: Compliance
- Endpoint: ruleAssociation
- Method: POST
- Path: /api/json/ncmcompliance/ruleAssociation
- Anchor: updateruleassociations
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#updateruleassociations

## Description

Allows to associate the give rule to selected rule groups and policies

## Example URL

```
http://localhost:8060/api/json/ncmcompliance/ruleAssociation?apiKey=********&RULE_ID=901&SELECTED_POLICY_IDS=[301,302]&SELECTED_RG_IDS=[201,202]
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| RULE_ID | long | yes | Unique identifier of the rule |
| SELECTED_POLICY_IDS | JSONArray | No | Unique identifier of the policies |
| SELECTED_RG_IDS | JSONArray | No | Unique identifier of the rule groups |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{"statusMsg":"Rule association updated successfully.","isSuccess":true}
```
