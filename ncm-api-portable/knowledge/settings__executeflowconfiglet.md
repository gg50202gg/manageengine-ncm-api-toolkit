# Execute Flow Configlet — NCM REST API

- Category: Settings
- Endpoint: exportFlowConfig
- Method: POST
- Path: /api/json/ncmsettings/exportFlowConfig
- Anchor: executeflowconfiglet
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#executeflowconfiglet

## Description

Executes the Flow Export Configlet, which is used to export configuration flows for the specified devices.

## Example URL

```
http://localhost:8060/api/json/ncmsettings/exportFlowConfig?apiKey=********&RESOURCE_IDS=[101,102,103]
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| RESOURCE_IDS | JSONArray | No | Resource ids of the devices |
| Configlets | JSONArray | No | Details of configlets that needs to be applied to the device. Json array should be in below format [{"Id":"{{Configlet Id}}","TemplateContents": "{{Actual configlet script that needs to be applied}}","TemplateName":"{{Configlet Name}},"TemplateType":"{{Type of configlet . It can be COMMAND_LINE_MODE or ADVANCED_COMMAND_LINE_MODE or TFTP_FILE_TRANSFER_MODE}}","Description":"{{Description of the template}}"}] |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
  "statusMsg": "Upload of template CiscoRouter_FlowExport to the selected device(s) is in progress",
  "isSuccess": true
}
```
