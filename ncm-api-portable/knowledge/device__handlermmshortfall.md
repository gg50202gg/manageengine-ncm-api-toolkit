# Handle RMM Shortfall — NCM REST API

- Category: Device
- Endpoint: handleRMMShortfall
- Method: POST
- Path: /api/json/ncmdevice/handleRMMShortfall
- Anchor: handlermmshortfall
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#handlermmshortfall

## Description

This API is used only when NCM is used as addon in RMM Central. It is used to mark a device deleted, managed or unmanaged. In RMM we do not delete the devices in NCM directly as it doesn't sit well with RMM framework. So we mark them as deleted and then the framework takes care of the actual deletion.

## Example URL

```
http://localhost:8060/api/json/ncmdevice/handleRMMShortfall?apiKey=********&DEVICE_IDS=[301,305,309]&OPERATION_TYPE="UNMANAGE"
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| DEVICE_IDS | JSONArray | No | Unique identifiers of the resource that needs to be marked |
| RESOURCEID | JSONArray | No | This parameter is deprecated and will be removed in an upcoming release. It is not in use anymore. |
| OPERATION_TYPE | - | No | Status of the resource that needs to be marked, it can be DELETE, MANAGE or UNMANAGE |

## Sample response (HTTP 200)

```json
{"statusMsg": "The device handle RMM Shortfall process has been initiated successfully","isSuccess": true}
```
