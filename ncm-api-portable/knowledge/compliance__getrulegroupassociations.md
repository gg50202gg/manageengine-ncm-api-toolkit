# Get Rule Group Associations — NCM REST API

- Category: Compliance
- Endpoint: getRuleGroupAssociation
- Method: GET
- Path: /api/json/ncmcompliance/getRuleGroupAssociation
- Anchor: getrulegroupassociations
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getrulegroupassociations

## Description

Returns all the available and associated rule groups and policies for the given rule group

## Example URL

```
http://localhost:8060/api/json/ncmcompliance/getRuleGroupAssociation?apiKey=********&RULE_GROUP_ID=201
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| RULE_GROUP_ID | long | yes | Unique identifier of the rule group |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
    "associatedPolicyIds": [
        305,
        301,
        302
    ],
    "statusMsg": "Rule group association details retrieval is success",
    "associatedRgIds": [],
    "isDistributed": false,
    "availableRuleGroups": [
        {
            "name": "Test RG 2",
            "ID": 303
        }
    ],
    "associatedPolicies": [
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
    "associatedRuleGroups": [],
    "availablePolicies": [
        {
            "name": "Test Policy",
            "ID": 304
        }
    ],
    "isSuccess": true
}
```
