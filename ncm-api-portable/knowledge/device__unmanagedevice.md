# Unmanage Device — NCM REST API

- Category: Device
- Endpoint: unmanage
- Method: POST
- Path: /api/json/ncmdevice/unmanage
- Anchor: unmanagedevice
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#unmanagedevice

## Description

This API is used to update the management status of selected network devices by marking them "unmanaged", effectively excluding them from NCM operations. This option is useful when you want to retain configuration data and related information for the devices without actively managing them, as an alternative to deleting the devices immediately.

## Example URL

```
http://localhost:8060/api/json/ncmdevice/unmanage?apiKey=********&RESOURCEID=[101,102,103]
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| RESOURCEID | JSONArray | No | Resource ids of the devices |

## Sample response (HTTP 200)

```json
{
    "statusMsg": "Device(s) status changed to 'Unmanage' successfully ",
    "isSuccess": true
}
```
