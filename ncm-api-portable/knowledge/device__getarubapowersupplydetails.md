# Get Aruba Power Supply Details — NCM REST API

- Category: Device
- Endpoint: getArubaPowerSupplyDetails
- Method: GET
- Path: /api/json/ncmdevice/getArubaPowerSupplyDetails
- Anchor: getarubapowersupplydetails
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#getarubapowersupplydetails

## Description

This API retrieves aruba device's power supply details.
This API is specific to devices running ArubaOS firmware. For devices from other firmware , power supply is hidden.

## Example URL

```
http://localhost:8060/api/json/ncmdevice/getArubaPowerSupplyDetails?apiKey=********&deviceId=301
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
                2,
                "10.5.X.X",
                "J9829A",
                "INXXXF0XX",
                "Powered",
                "AC 120V/240V",
                "70",
                "1100"
            ]
        },
        {
            "id": 1,
            "cell": [
                1,
                "10.5.X.X",
                "J9829A",
                "INXXXF0XX",
                "Powered",
                "AC 120V/240V",
                "76",
                "1100"
            ]
        }
    ]
}
```
