# Get Complete Rule Result Details — NCM REST API

- Category: Compliance
- Endpoint: getRuleResult
- Method: GET
- Path: /api/json/ncmcompliance/getRuleResult
- Anchor: getcompleteruleresultdetails
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getcompleteruleresultdetails

## Description

Return the rule result object for every validation items configured for the rule

## Example URL

```
http://localhost:8060/api/json/ncmcompliance/getRuleResult?apiKey=********&ruleId=601&resultId=1001&complianceResult=Violation
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| policyId | long | No | Unique identifier of the policy |
| resPolicyId | long | No | Unique identifier of the resource and policy mapping |
| ruleId | long | yes | Unique identifier of the rule |
| resourceId | long | No | Unique identifier of the device |
| itemId | long | No | Unique identifier of the rule item |
| pageNo | int | No | Grid page number |
| viewsPerPage | int | No | Views per page present in grid. Lists only selected number of data per page. |
| uniqueId | - | No | Identifies each children of an item result like each block result of block match item |
| resultId | - | No | Unique identifier of policy, rule, resource and their corresponding result mapping |
| complianceResult | - | No | Used to filter result data based on compliance status |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
  "result": [
    {
      "variableValues": {
        "globalVariable": "S+"
      },
      "result": {
        "conditionsResult": [
          {
            "result": false,
            "criteria": {
              "condition": "SHOULD_CONTAIN",
              "pattern": "test pattern S+",
              "count": -1,
              "id": "1",
              "operator": "false"
            },
            "matcherInfos": []
          }
        ],
        "finalResult": false
      },
      "itemId": 1763531855124848,
      "itemDetails": {
        "trueLink": 1763531865276536,
        "scope": {
          "details": {
            "commandTemplatedId": 301,
            "selectedField": "",
            "selectedVariable": ""
          },
          "type": "COMMAND_OUTPUT"
        },
        "falseLink": 1763531867052379,
        "id": 1763531855124848,
        "operation": {
          "details": {
            "criteria": {
              "criteriaList": [
                {
                  "condition": "SHOULD_CONTAIN",
                  "pattern": "test pattern $globalVariable",
                  "count": -1,
                  "id": "1",
                  "operator": "false"
                }
              ],
              "criteriaExpression": ""
            },
            "name": "Test"
          },
          "type": "CONDITION"
        }
      },
      "type": "CONDITION"
    },
    {
      "itemId": 1763531867052379,
      "remediationProcedure": "",
      "remediationConfiglet": -1,
... (95 lines total)
```
