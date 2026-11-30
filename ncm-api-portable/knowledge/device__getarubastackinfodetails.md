# Get Aruba Stack Info Details — NCM REST API

- Category: Device
- Endpoint: getArubaCXStackInfo
- Method: GET
- Path: /api/json/ncmdevice/getArubaCXStackInfo
- Anchor: getarubastackinfodetails
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#getarubastackinfodetails

## Description

This API retrieves aruba device's stack info details.
This API is specific to devices running ArubaOS firmware. For devices from other firmware , stack info is hidden.

## Example URL

```
http://localhost:8060/api/json/ncmdevice/getArubaCXStackInfo?apiKey=********&deviceId=301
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
    "records": "1",
    "page": 1,
    "rows": [
        {
            "id": 1,
            "cell": [
                1,
                "10.5.X.X",
                "00010XXX-XXX65XXX",
                "XX:XX:73:XX:57:XX",
                "Ring",
                "Active",
                "26d 11h 2m",
                "KB.16.XX.XXXX"
            ]
        }
    ]
}
```
