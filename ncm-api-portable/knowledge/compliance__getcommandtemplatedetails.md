# Get Command Template Details — NCM REST API

- Category: Compliance
- Endpoint: getCommandTemplateDetails
- Method: GET
- Path: /api/json/ncmcompliance/getCommandTemplateDetails
- Anchor: getcommandtemplatedetails
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getcommandtemplatedetails

## Description

Returns complete data of the command template

## Example URL

```
http://localhost:8060/api/json/ncmcompliance/getCommandTemplateDetails?apiKey=********&templateId=301
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| templateId | long | yes | Unique identifier of the command template |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
    "msg": "Command Template Details Retrieved Successfully",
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
            "command": "test response command $COMMAND",
            "timeout": 20000,
            "cliRequestTimeout": 20000
        }
    ],
    "isSuccess": true
}
```
