# Get Configlet Pre Execution Details — NCM REST API

- Category: Settings
- Endpoint: exeTemplatePreRenders
- Method: GET
- Path: /api/json/ncmsettings/exeTemplatePreRenders
- Anchor: getconfigletpreexecutiondetails
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getconfigletpreexecutiondetails

## Description

Provides the necessary details needed to execute a specified configlet, allowing validation before actual execution.

## Example URL

```
http://localhost:8060/api/json/ncmsettings/exeTemplatePreRenders?apiKey=********&TEMPLATE_ID=12
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| TEMPLATE_ID | long | No | ID of the configlet |
| TEMPLATE_NAME | - | No | Specify the name of the template to be referenced. |
| IS_REMEDIATION | boolean | No | Indicates whether the template is used for remediation purposes. Set to true if the template performs corrective actions when a compliance rule fails on a device. This flag is used to render remediation configlets in the UI. |
| comprule_id | long | No | Identifier of the compliance rule associated with the remediation template. Used to render the remediation configlet linked to the corresponding rule in the UI. |
| policy_id | long | No | Specify the compliance policy id to which the rule with remediation template is associated. It is used to render remediation configlet associated with them in UI |

## Sample response (HTTP 200)

```json
{
  "templateType": "COMMAND_LINE_MODE",
  "IsDeviceGroupSelected": false,
  "LoginId": 1,
  "UnselectedHostMap": {
    "1": "10.5.x.x",
    "2": "10.5.x.x",
    "3": "10.5.x.x",
    "4": "10.5.x.x"
  },
  "TEMPLATE_VAR_LIST": [],
  "defaultParams": {
    "NETFLOW_IP": "10.5.x.x",
    "SERVER_IP": "10.5.x.x",
    "OPM_SERVER_IP": "10.5.x.x",
    "FWA_SYSLOG_PORT": 1514,
    "NCM_SERVER_IP": "10.5.x.x",
    "NCM_SYSLOG_PORT": 514,
    "NETFLOW_PORT": "9996"
  },
  "DeviceGroupMap": {
    "1": "All Devices Group",
    "2": "CiscoRouter Group",
    "3": "CiscoSwitch Group",
    "4": "Backup Failure Group"
  },
  "DeviceGroupDescriptionMap": {
    "1": "ncm.default_devicegroup.description",
    "2": "This device group contains all the cisco routers present in the inventory",
    "3": "This device group contains all the cisco switches present in the inventory",
    "4": "This device group contains all the cisco routers present in the inventory"
  },
  "templateId": 12,
  "vendorName": "All",
  "tagName": "Los Angeles",
  "SHOW_ADD_DEVICEGROUP_LINK": true,
  "TEMPLATE_CONTENTS": "show version",
  "BACKUP_BEFORE_TEMPLATE": true,
  "templateName": "Testing Script",
  "ConfigletTypes": {
    "ADVANCED_COMMAND_LINE_MODE": "Advanced Script Execution Mode",
    "COMMAND_LINE_MODE": "Script Execution Mode",
    "TFTP_FILE_TRANSFER_MODE": "File Transfer Mode"
  },
  "SelectedHostSortedMap": [],
  "commandLineMode": true,
  "BACKUP_AFTER_TEMPLATE": true,
  "TEMPLATE_TYPE": "Execute",
  "SelectedHostMap": {}
}
```
