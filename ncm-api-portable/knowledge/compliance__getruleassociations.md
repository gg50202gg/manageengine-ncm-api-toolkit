# Get Rule Associations — NCM REST API

- Category: Compliance
- Endpoint: getRuleAssociation
- Method: GET
- Path: /api/json/ncmcompliance/getRuleAssociation
- Anchor: getruleassociations
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getruleassociations

## Description

Returns all the available and associated rule groups and policies for the given rule

## Example URL

```
http://localhost:8060/api/json/ncmcompliance/getRuleAssociation?apiKey=********&RULE_ID=901
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| RULE_ID | long | yes | Unique identifier of the rule |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
    "associatedPolicyIds": [],
    "statusMsg": "Rule association details retrieval is success",
    "associatedRgIds": [],
    "isDistributed": false,
    "availableRuleGroups": [
        {
            "name": "Test rule group",
            "ID": 302
        },
        {
            "name": "Test RG 2",
            "ID": 303
        }
    ],
    "associatedPolicies": [],
    "associatedRuleGroups": [],
    "availablePolicies": [
        {
            "name": "Test Policy",
            "ID": 304
        },
        {
            "name": "Test compliance policy",
            "ID": 305
        },
        {
            "name": "Test policy",
            "ID": 301
        },
        {
            "name": ".clone",
            "ID": 302
        }
    ],
    "isSuccess": true
}
```
