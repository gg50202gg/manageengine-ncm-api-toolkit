# Delete Device — NCM REST API

- Category: Device
- Endpoint: deleteDevice
- Method: POST
- Path: /api/json/ncmdevice/deleteDevice
- Anchor: deletedevice
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#deletedevice

## Description

This API deletes the specified devices from NCM, removing all associated information such as configurations, drafts, credentials, hardware details, and more. Additionally, devices are deleted one by one in the backend, as removing large amounts of data such as configurations may take some time.

## Example URL

```
http://localhost:8060/api/json/ncmdevice/deleteDevice?apiKey=********&DEVICE_IDS=[301,302]
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| DEVICE_IDS | JSONArray | No | Resource ids of the devices |

## Sample response (HTTP 200)

```json
{
    "statusMsg": "The device deletion process has been initiated successfully",
    "isSuccess": true
}
```
