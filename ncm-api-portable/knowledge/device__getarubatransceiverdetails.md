# Get Aruba Transceiver Details — NCM REST API

- Category: Device
- Endpoint: getArubaTransceiverDetails
- Method: GET
- Path: /api/json/ncmdevice/getArubaTransceiverDetails
- Anchor: getarubatransceiverdetails
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#getarubatransceiverdetails

## Description

This API retrieves aruba device's transceiver details.
This API is specific to devices running ArubaOS firmware. For devices from other firmware , transceiver is hidden.

## Example URL

```
http://localhost:8060/api/json/ncmdevice/getArubaTransceiverDetails?apiKey=********&deviceId=301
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
                "1/A1",
                "XXX1KN9XXX",
                "JL66XX",
                "unsupported",
            ]
        }
    ]
}
```
