# Get Device VLAN Details — NCM REST API

- Category: Device
- Endpoint: getDevVlanDetails
- Method: GET
- Path: /api/json/ncmdevice/getDevVlanDetails
- Anchor: getdevicevlandetails
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#getdevicevlandetails

## Description

This API retrieves VLAN information for the specified device, including details such as VLAN ID, name, index, and status.

## Example URL

```
http://localhost:8060/api/json/ncmdevice/getDevVlanDetails?apiKey=********&deviceId=301
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| deviceId | long | yes | Resource id of the device |

## Sample response (HTTP 200)

```json
{
    "total": 1,
    "records": "5",
    "page": 1,
    "rows": [
        {
            "id": 41,
            "cell": [
                41,
                "default",
                1,
                "unknown"
            ]
        },
        {
            "id": 42,
            "cell": [
                42,
                "fddi-default",
                1002,
                "unknown"
            ]
        },
        {
            "id": 43,
            "cell": [
                43,
                "token-ring-default",
                1003,
                "unknown"
            ]
        },
        {
            "id": 44,
            "cell": [
                44,
                "fddinet-default",
                1004,
                "unknown"
            ]
        },
        {
            "id": 45,
            "cell": [
                45,
                "trnet-default",
                1005,
                "unknown"
            ]
        }
    ]
}
```
