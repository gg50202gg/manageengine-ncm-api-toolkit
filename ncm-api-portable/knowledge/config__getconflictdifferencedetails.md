# Get Conflict Difference Details — NCM REST API

- Category: Config
- Endpoint: getConflictDiffdetails
- Method: GET
- Path: /api/json/ncmconfig/getConflictDiffdetails
- Anchor: getconflictdifferencedetails
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/config.html#getconflictdifferencedetails

## Description

Fetches Diff Content in Configuration Conflict. Use LEFT_CONFIG_TYPE, LEFT_CONFIG_ID, RIGHT_CONFIG_TYPE, and RIGHT_CONFIG_ID together to retrieve the actual configuration difference. If deviceId or fileId is used instead, diff content will not be available.

## Example URL

```
http://localhost:8060/api/json/ncmconfig/getConflictDiffdetails?apiKey=********&fileId=601
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| deviceId | long | No | Resource id of the device |
| fileId | long | No | Id of the configuration file type.ie Id of running configuration file or startup configuration file or any custom configuration file |
| LEFT_CONFIG_TYPE | - | No | Indicates the type of the left-hand configuration. Set to VERSION if the configuration ID refers to a version, or DRAFT if it refers to a draft. |
| LEFT_CONFIG_ID | long | No | The left-hand configuration ID. Based on the config type, this will be either a Version ID or Draft ID. |
| RIGHT_CONFIG_TYPE | - | No | Indicates the type of the right-hand configuration. Set to VERSION if the configuration ID refers to a version, or DRAFT if it refers to a draft. |
| RIGHT_CONFIG_ID | long | No | The right-hand configuration ID. Based on the config type, this will be either a Version ID or Draft ID. |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
  "showDiff": true,
  "LEFT_RESOURCE_NAME": "10.5.X.X",
  "RIGHT_RESOURCE_NAME": "10.5.X.X",
  "LEFT_VERSION_NO": "Version 1",
  "RIGHT_VERSION_NO": "Version 11",
  "modifiedCount": "6",
  "addedCount": "0",
  "deletedCount": "0",

  "diffLeft": [
    {
      "rowData": "version 11.3(c)",
      "styleClass": "diffModifiedLine"
    },
    {
      "rowData": " mtu 15001",
      "styleClass": "diffModifiedLine"
    }
  ],

  "diffRight": [
    {
      "rowData": "version 11.6(c)",
      "styleClass": "diffModifiedLine"
    },
    {
      "rowData": " mtu 15002",
      "styleClass": "diffModifiedLine"
    }
  ]
}
```
