# Get Command Execution Output — NCM REST API

- Category: Compliance
- Endpoint: getRuleCommandOutputResult
- Method: GET
- Path: /api/json/ncmcompliance/getRuleCommandOutputResult
- Anchor: getcommandexecutionoutput
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getcommandexecutionoutput

## Description

Returns the command template execution for the selected rule's selected item's selected result item for the selected device

## Example URL

```
http://localhost:8060/api/json/ncmcompliance/getRuleCommandOutputResult?apiKey=********&ruleId=601&itemId=1763531855124848&resourceId=8&resultId=91200580768400_4493
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| ruleId | long | yes | Unique identifier of the rule |
| itemId | long | No | Unique identifier of the rule item |
| resourceId | long | No | Unique identifier of the device |
| uniqueId | - | No | Identifies each children of an item result like each block result of block match item |
| resultId | - | No | Unique identifier of policy, rule, resource and their corresponding result mapping |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
    "commandOutput": "n-bash: test: response: unary operator expectednroot@abc-ef12-1:~# ",
    "templateName": "Test command template",
    "isDistributed": false,
    "templateDesc": "test description",
    "commandsList": [
        {
            "recordId": "ComplianceScriptExecution_Test_command_template_rec_0_90054919353100",
            "messageSuffix": "${LF}",
            "interactionId": "ComplianceScriptExecution_Test_command_template_ispec_0_90054919353100",
            "executionGroupId": 2401,
            "promptActionId": "NA",
            "id": 0,
            "sequenceId": 0,
            "prompt": "${UserInput:EnablePrompt}",
            "command": "test paging command",
            "timeout": 20000,
            "cliRequestTimeout": 20000
        },
        {
            "recordId": "ComplianceScriptExecution_Test_command_template_rec_1_90054919353100",
            "messageSuffix": "${LF}",
            "interactionId": "ComplianceScriptExecution_Test_command_template_ispec_1_90054919353100",
            "executionGroupId": 2401,
            "responseSelection": true,
            "promptActionId": "NA",
            "id": 1,
            "sequenceId": 1,
            "prompt": "${UserInput:EnablePrompt}",
            "command": "test response command",
            "timeout": 20000,
            "cliRequestTimeout": 20000
        }
    ],
    "isSuccess": true
}
```
