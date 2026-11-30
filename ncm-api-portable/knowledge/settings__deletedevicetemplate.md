# Delete Device Template — NCM REST API

- Category: Settings
- Endpoint: deleteDeviceTemplate
- Method: POST
- Path: /api/json/ncmsettings/deleteDeviceTemplate
- Anchor: deletedevicetemplate
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#deletedevicetemplate

## Description

Deletes a specific device template

## Example URL

```
http://localhost:8060/api/json/ncmsettings/deleteDeviceTemplate?apiKey=********&DEVICETEMPLATEID=101
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| DEVICETEMPLATEID | long | yes | Unique ID of the device template to delete. |

## Sample response (HTTP 200)

```json
{
  "statusMsg": "Device template Transition Networks Switch is deleted successfully.",
  "isSuccess": true
}
```
