# Get Aruba Inventory Details — NCM REST API

- Category: Device
- Endpoint: getArubaInventoryDetails
- Method: GET
- Path: /api/json/ncmdevice/getArubaInventoryDetails
- Anchor: getarubainventorydetails
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#getarubainventorydetails

## Description

This API retrieves aruba device's inventory details.
This API is specific to devices running ArubaOS-CX firmware. For devices from other firmware , inventory is empty.

## Example URL

```
http://localhost:8060/api/json/ncmdevice/getArubaInventoryDetails?apiKey=********&deviceId=301
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| deviceId | long | Yes | Resource id of the device |

## Sample response (HTTP 200)

```json
{
    "total": 1,
    "records": "2",
    "page": 1,
    "rows": [
        {
            "id": 2,
            "cell": [
                1,
                "10.5.X.X",
                "Management Module",
                "1/1",
                "X0X3XX",
                "Management Module",
                "SXXXKMG0XX",
                "1"
            ]
        },
        {
            "id": 1,
            "cell": [
                1,
                "10.5.X.X",
                "Chassis",
                "1",
                "XXX2XX",
                "6405 Chassis",
                "SXXXKM7XXX",
                "1"
            ]
        }
    ]
}
```
