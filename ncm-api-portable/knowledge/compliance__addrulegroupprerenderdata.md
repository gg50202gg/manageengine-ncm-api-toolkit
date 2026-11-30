# Add Rule Group Prerender Data — NCM REST API

- Category: Compliance
- Endpoint: getRuleGroupPreRenders
- Method: GET
- Path: /api/json/v2/ncmcompliance/getRuleGroupPreRenders
- Anchor: addrulegroupprerenderdata
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#addrulegroupprerenderdata

## Description

Returns all the prerender data for add operations of rule group

## Example URL

```
http://localhost:8060/api/json/v2/ncmcompliance/getRuleGroupPreRenders?apiKey=********
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
  "addRuleGroup": {
    "allRuleGroups": [
      {
        "ruleGroupName": "Test rule group",
        "ruleGroupId": 302
      },
      {
        "ruleGroupName": "Test RG 2",
        "ruleGroupId": 303
      },
      {
        "ruleGroupName": "Test Rule group",
        "ruleGroupId": 305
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
