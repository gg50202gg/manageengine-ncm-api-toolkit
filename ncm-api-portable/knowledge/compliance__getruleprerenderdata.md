# Get Rule Prerender Data — NCM REST API

- Category: Compliance
- Endpoint: getRulePreRenders
- Method: GET
- Path: /api/json/v2/ncmcompliance/getRulePreRenders
- Anchor: getruleprerenderdata
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getruleprerenderdata

## Description

Returns all the prerender data of a rule

## Example URL

```
http://localhost:8060/api/json/v2/ncmcompliance/getRulePreRenders?apiKey=********&COMPRULE_ID=901&IS_SAMPLE=true
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| COMPRULE_ID | long | yes | Unique identifier of the rule |
| IS_SAMPLE | boolean | No | Boolean value indicating if the rule is sample rule. By default it is false for the standard and custom rules. |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
    "variables": [
        {
            "variableType": "USER_INPUT",
            "displayName": "",
            "name": "$globalVariable",
            "isGlobal": true,
            "description": "",
            "id": 1763532658567579,
            "value": "S+",
            "isUsed": true
        }
    ],
    "isStandard": false,
    "isManualReviewRequired": false,
    "isDistributed": false,
    "ruleType": "FLOW",
    "name": ".clone",
    "description": "test description",
    "groups": [
        {
            "trueLink": false,
            "scope": {
                "type": "STARTUP"
            },
            "falseLink": false,
            "id": 99761657597675,
            "operation": {
                "details": {},
                "type": "COMPLIANT"
            }
        },
        {
            "trueLink": 99761657669431,
            "scope": {
                "type": "STARTUP"
            },
            "falseLink": false,
            "id": 99761657666923,
            "operation": {
                "details": {},
                "type": "START"
            }
        },
        {
            "trueLink": 99761657597675,
            "scope": {
                "details": {
                    "commandTemplatedId": 301,
                    "selectedField": "",
                    "selectedVariable": ""
                },
                "type": "COMMAND_OUTPUT"
            },
            "falseLink": 99761657671237,
            "id": 99761657669431,
            "operation": {
                "details": {
                    "criteria": {
                        "criteriaList": [
... (96 lines total)
```
