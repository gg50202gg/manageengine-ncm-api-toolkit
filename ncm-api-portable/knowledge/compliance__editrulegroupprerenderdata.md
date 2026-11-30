# Edit Rule Group Prerender Data — NCM REST API

- Category: Compliance
- Endpoint: getRuleGroupPreRenders
- Method: GET
- Path: /api/json/v2/ncmcompliance/getRuleGroupPreRenders
- Anchor: editrulegroupprerenderdata
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#editrulegroupprerenderdata

## Description

Returns all the prerender data for edit operations of rule group

## Example URL

```
http://localhost:8060/api/json/v2/ncmcompliance/getRuleGroupPreRenders?apiKey=********&COMPRULEGROUP_ID=305
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| COMPRULEGROUP_ID | long | yes | Unique identifier of the rule group |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
  "editRuleGroup": {
    "ruleGroupId": 305,
    "ruleGroupName": "Test Rule group",
    "ruleGroupDesc": "[NA]",
    "isStandard": false,
    "isDistributed": false,
    "associatedRuleGroups": [
      302
    ],
    "associatedRules": [],
    "allRuleGroups": [
      {
        "ruleGroupName": "Test rule group",
        "ruleGroupId": 302
      },
      {
        "ruleGroupName": "Test RG 2",
        "ruleGroupId": 303
      }
    ],
    "allRules": [
      {
        "ruleName": "Test rule",
        "ruleId": 901
      },
      {
        "ruleName": ".clone",
        "ruleId": 902
      },
      {
        "ruleName": "Test compliance rule",
        "ruleId": 904
      }
    ]
  }
}
```
