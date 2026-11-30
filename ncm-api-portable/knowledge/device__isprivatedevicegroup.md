# Is Private Device Group — NCM REST API

- Category: Device
- Endpoint: isPrivateDeviceGroup
- Method: GET
- Path: /api/json/ncmdevice/isPrivateDeviceGroup
- Anchor: isprivatedevicegroup
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#isprivatedevicegroup

## Description

This API is used to check if the specified device group is a Private Group or not.

## Example URL

```
http://localhost:8060/api/json/ncmdevice/isPrivateDeviceGroup?apiKey=********&DEVICE_GROUP_ID=101
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| DEVICE_GROUP_ID | String | No | ID of the device group. This value can be obtained from the response of getDeviceGroupsList API. |

## Sample response (HTTP 200)

```json
{"isPrivateDeviceGroup":false,"isSuccess":true}
```
