# Get Aruba Stack Member Details — NCM REST API

- Category: Device
- Endpoint: getArubaCXStackMemberDetails
- Method: GET
- Path: /api/json/ncmdevice/getArubaCXStackMemberDetails
- Anchor: getarubastackmemberdetails
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#getarubastackmemberdetails

## Description

This API retrieves aruba device's stack member details.
This API is specific to devices running ArubaOS firmware. For devices from other firmware , stack member is hidden.

## Example URL

```
http://localhost:8060/api/json/ncmdevice/getArubaCXStackMemberDetails?apiKey=********&deviceId=301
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
                "Fan Tray",
                "1/1",
                "JL66XX",
                "X751 FB Fan Tray",
                "XXX1KN9XXX",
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
                "JL66XX",
                "XXXX 48-port 1GbE Class 4 PoE and 4-port ...",
                "XXXKN00XX",
                "3"
            ]
        }
    ]
}
```
