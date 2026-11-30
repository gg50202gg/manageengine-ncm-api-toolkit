# Get Device Count — NCM REST API

- Category: Device
- Endpoint: getDeviceCount
- Method: GET
- Path: /api/json/ncmdevice/getDeviceCount
- Anchor: getdevicecount
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#getdevicecount

## Description

This API is used to get the total number of Managed Devices available for an user.

## Example URL

```
http://localhost:8060/api/json/ncmdevice/getDeviceCount?apiKey=********
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |

## Sample response (HTTP 200)

```json
{
    "count": 15
}
```
