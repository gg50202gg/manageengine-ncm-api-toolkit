# Execute Configuration Sync Action — NCM REST API

- Category: Config
- Endpoint: exeConfigSyncAction
- Method: POST
- Path: /api/json/ncmconfig/exeConfigSyncAction
- Anchor: executeconfigurationsyncaction
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/config.html#executeconfigurationsyncaction

## Description

Copies the device’s current running configuration to the startup configuration, ensuring changes are saved and preventing configuration loss after a reboot or unexpected failure.

## Example URL

```
http://localhost:8060/api/json/ncmconfig/exeConfigSyncAction?apiKey=********&DEVICE_IDS=[305,45001]
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| DEVICE_IDS | JSONArray | No | Resource IDs of the devices whose running configuration needs to be copied to the startup configuration. |
| DEVICE_GROUP_ID | long | No | ID of the device group containing the devices to perform this operation on. |

## Sample response (HTTP 200)

```json
{
  "SUPPORTED_RESOURCEID_LIST": [
    305
  ],
  "statusMsg": "Configuration synchronization operation has been scheduled successfully",
  "Success for device:": 305,
  "NOT_SUPPORTED_DEVICES_LIST": [],
  "NOT_SUPPORTED_RESOURCEID_LIST": [],
  "FAILED_RESOURCEID_LIST": [],
  "FAILED_DEVICES_LIST": [],
  "isSuccess": true
}
```
