# Get Aruba Module Details — NCM REST API

- Category: Device
- Endpoint: getArubaModuleDetails
- Method: GET
- Path: /api/json/ncmdevice/getArubaModuleDetails
- Anchor: getarubamoduledetails
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#getarubamoduledetails

## Description

This API retrieves aruba device's module details.
This API is specific to devices running ArubaOS firmware. For devices from other firmware , module is hidden.

## Example URL

```
http://localhost:8060/api/json/ncmdevice/getArubaModuleDetails?apiKey=********&deviceId=301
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
                "MM2",
                "HP J9827A Management Module 54XXX",
                "XX83G4XXXX",
                "Standby",
                "YES",
                "1"
            ]
        },
        {
            "id": 1,
            "cell": [
                1,
                "10.5.X.X",
                "MM1",
                "HP J9827A Management Module 54XXX",
                "XX77GXXXX",
                "Active",
                "YES",
                "1"
            ]
        }
    ]
}
```
