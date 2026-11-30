# Is IPAddress Available — NCM REST API

- Category: Device
- Endpoint: isIPAvailable
- Method: GET
- Path: /api/json/ncmdevice/isIPAvailable
- Anchor: isipaddressavailable
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#isipaddressavailable

## Description

This API checks if a device exists with the specified IP address.
If a matching device is found, the API returns the resourceId of the device and a success status message.
If no matching device is found, the API returns -1 for resourceId with an appropriate failure status message.

## Example URL

```
http://localhost:8060/api/json/ncmdevice/isIPAvailable?apiKey=********&IPADDRESS="192.168.XX.XX"
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| IPADDRESS | - | yes | The IP address of the device to be verified. |

## Sample response (HTTP 200)

```json
{
    "resourceId": 301,
    "statusMsg": "Success",
    "ErrorType": "NoError",
    "isSuccess": true
}
```
