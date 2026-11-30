# Execute Configlet — NCM REST API

- Category: Settings
- Endpoint: execConfiglet
- Method: POST
- Path: /api/json/ncmsettings/execConfiglet
- Anchor: executeconfiglet
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#executeconfiglet

## Description

Executes a specific configlet on the selected devices or device groups. The API allows setting pre/post backup preferences and defining script variables during execution.

## Example URL

```
http://localhost:8060/api/json/ncmsettings/execConfiglet?apiKey=********&ComponentSelection=DeviceGroup&DEVICEGROUPSELECTION=14&TEMPLATE_ID=87&BACKUP_BEFORE_TEMPLATE=true&BACKUP_AFTER_TEMPLATE=true
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| DEVICEGROUPSELECTION | long | No | Identifier of the selected device group on which the configlet should be executed.Applicable if "DeviceGroup" is provided |
| EXEC_TYPE | - | No | Use this parameter and set its value to "REMEDIATION" only when executing the configlet to resolve violations triggered by failed compliance rules. |
| TEMPLATE_ID | long | No | Unique identifier of the configlet to be executed. |
| ComponentSelection | - | No | Mode of device selection. Choose either of the following Device Group - If wants to execute configlet on a specific group of devices SpecificDevice - If wants to execute configlet on specific set of devices |
| SELECTEDDEVICES | JSONArray | No | List of resource Ids on the which configlet wants be executed. Applicable if "SpecificDevice" is provided |
| BACKUP_BEFORE_TEMPLATE | boolean | No | Indicates whether to perform a backup before executing the configlet |
| BACKUP_AFTER_TEMPLATE | boolean | No | Indicates whether to perform a backup after executing the configlet |
| VARIABLES | JSONObject | No | Defines variable names and their corresponding values used in the configlet script. Format: {"variable1":"val1","variable2":"val2"} Eg : {"logout_no","5"} |
| VAR_NAME | JSONArray | No | @Depricated param |

## Sample response (HTTP 200)

```json
{
  "EXECUTION_ID": 8,
  "statusMsg": "Upload of template Cisco_Show_Version_Script to the selected device group is in progress",
  "downloadNeedsApproval": false,
  "isSuccess": true
}
```
