# Get Configlet Details — NCM REST API

- Category: Settings
- Endpoint: configletPreRenders
- Method: GET
- Path: /api/json/ncmsettings/configletPreRenders
- Anchor: getconfigletdetails
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getconfigletdetails

## Description

This API fetches all necessary details and dependencies required to preview or validate the configlet content prior adding or editing it

## Example URL

```
http://localhost:8060/api/json/ncmsettings/configletPreRenders?apiKey=********&TEMPLATE_ID=8
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| TEMPLATE_ID | long | No | Unique identifier of the configlet to be pre-rendered before editing. |
| DEVICETEMPLATEID | long | No | Unique identifier of the device template to which the configlet is associated |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
  "TEMPLATE_NAMES": [
    "Cisco_Syslog_Configurations",
    "SNMP_Disable",
    "Cisco_Change_Password_Script",
    "Cisco_PIX_ASA_7_x_Forward_Syslog_Script",
    "Cumulus VLAN Creation"
  ],
  "VendorName": "AlliedTelesis",
  "Description": "Disable syslog for AlliedTelesis CenterCom 87XX",
  "TemplateType": "COMMAND_LINE_MODE",
  "templateId": "8",
  "TemplateContents": "destroy log output=$logout_no",
  "VENDOR_NAMES": [
    {
      "DisplayName": "All",
      "Name": "All"
    },
    {
      "DisplayName": "HPE (3Com)",
      "Name": "3Com"
    },
    {
      "DisplayName": "A10Networks",
      "Name": "A10Networks"
    },
    {
      "DisplayName": "ZyXEL",
      "Name": "ZyXEL"
    }
  ],
  "BACKUP_BEFORE_TEMPLATE": true,
  "ConfigletTypes": {
    "ADVANCED_COMMAND_LINE_MODE": "Advanced Script Execution Mode",
    "COMMAND_LINE_MODE": "Script Execution Mode",
    "TFTP_FILE_TRANSFER_MODE": "File Transfer Mode",
    "PROG_CONFIGLET_MODE": "Programmable Configlets Mode"
  },
  "executionContext": "Multiple_Device",
  "BACKUP_AFTER_TEMPLATE": true,
  "TemplateName": "AlliedTelesis_87XX_Disable_Change_detection",
  "LOGIN_NAME": "system"
}
```
