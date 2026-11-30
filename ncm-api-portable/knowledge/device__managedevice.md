# Manage Device — NCM REST API

- Category: Device
- Endpoint: manage
- Method: POST
- Path: /api/json/ncmdevice/manage
- Anchor: managedevice
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#managedevice

## Description

This API is used to update the management status of selected network devices by marking them as "managed", enabling them to be actively managed through NCM operations.

## Example URL

```
http://localhost:8060/api/json/ncmdevice/manage?apiKey=********&RESOURCEID=[101,102,103]
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| RESOURCEID | JSONArray | No | Resource ids of the devices |

## Sample response (HTTP 200)

```json
{
    "statusMsg": "Device(s) status changed to 'Manage' successfully ",
    "isSuccess": true
}
```
