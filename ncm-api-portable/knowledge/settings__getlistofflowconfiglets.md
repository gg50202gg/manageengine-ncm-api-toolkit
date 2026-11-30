# Get List of Flow Configlets — NCM REST API

- Category: Settings
- Endpoint: addFlowConfigletsPreRender
- Method: GET
- Path: /api/json/ncmsettings/addFlowConfigletsPreRender
- Anchor: getlistofflowconfiglets
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getlistofflowconfiglets

## Description

Provides pre-rendered conifglet details for a specified device template. The API lists all available configlets and identifies which flow configlets are currently associated with the selected device template, allowing users to preview configlets before applying them.

## Example URL

```
http://localhost:8060/api/json/ncmsettings/addFlowConfigletsPreRender?apiKey=********&DEVICETEMPLATEID=101
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| DEVICETEMPLATEID | long | yes | Unique identifier of the device template for which pre-rendered flow configlet information needs to be fetched. |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
  "customTemplateMap": {
    "38": "Cisco_4000_4500_FlowExport",
    "39": "Catalyst_4500_FlowExport",
    "40": "Catalyst_6500_FlowExport",
    "41": "Catalyst_6500_CatOS",
    "42": "Cisco_3850_FlowExport",
    "43": "Cisco_CommonFlexible_FlowExport",
    "44": "CiscoASR1000_FlowExport",
    "45": "CiscoASR_12K_9K_FlowExport",
    "46": "Cisco3750_3560_FlowExport",
    "47": "CiscoASA_FlowExport"
  },
  "customTemplateSelMap": {
    "48": "Fortigate_FireWall_FlowExport",
    "49": "Juniper_ESeries_sFlowExport",
    "50": "Huawei_NetStream_FlowExport",
    "51": "FoundarySwitch_FlowExport"
  }
}
```
