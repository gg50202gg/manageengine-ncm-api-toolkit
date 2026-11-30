# Get Flow Configlet Details — NCM REST API

- Category: Settings
- Endpoint: getExportConfiglet
- Method: GET
- Path: "http://localhost:8060/api/json/ncmsettings/getExportConfiglet
- Anchor: getflowconfigletdetails
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getflowconfigletdetails

## Description

Retrieves the flow export configlets for a specific device. The API fetches all flow configlets associated with the device template to which the device belongs, along with their content, providing a preview before they are uploaded to the device.

## Example URL

```
"http://localhost:8060/api/json/ncmsettings/getExportConfiglet?apiKey=********&deviceId=1001&IF_NAMES=["GigabitEthernet0/1","GigabitEthernet0/2"]
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| deviceId | long | yes | Resource id of the device to which the flow configlet needs to applied |
| IF_NAMES | JSONArray | No | Interface Names for Flow Export |

## Sample response (HTTP 200)

```json
{
  "configlets": [
    {
      "Description": "Flow Export command for All Cisco IOS Router",
      "TemplateName": "CiscoRouter_FlowExport",
      "Id": 35,
      "TemplateType": "COMMAND_LINE_MODE",
      "TemplateContents": "Config tnip flow-export destination 10.5.X.X 8080nnip flow-export source 10.5.X.Xnip flow-export version 5nip flow-export version 5 origin-asnip flow-cache timeout active 1nip flow-cache timeout inactive 15nSnmp-server ifindex persistnexit"
    },
    {
      "Description": "Flow Export command for Cisco",
      "TemplateName": "Cisco_CommonFlexible_FlowExport",
      "Id": 43,
      "TemplateType": "COMMAND_LINE_MODE",
      "TemplateContents": "config tnflow exporter NFAexporterndestination 10.5.X.Xnsource 10.5.X.Xnexport-protocol version-9ntransport udp 8080ntemplate data timeout 60nexitnnflow monitor NFAmonitornrecord netflow-originalnexporter NFAexporterncache timeout active 60ncache timeout inactive 15nexit"
    }
  ]
}
```
