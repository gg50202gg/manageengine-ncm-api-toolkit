# Get Cisco Inventory — NCM REST API

- Category: Device
- Endpoint: getCiscoInventory
- Method: GET
- Path: /api/json/ncmdevice/getCiscoInventory
- Anchor: getciscoinventory
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#getciscoinventory

## Description

This API retrieves details from Cisco inventory data, including fields such as Name, Description, PID, VID, and Serial Number.
Note:
This API is specific to devices added under the Cisco vendor. For devices from other vendors, the response will be an empty list.

## Example URL

```
http://localhost:8060/api/json/ncmdevice/getCiscoInventory?apiKey=********&deviceId=301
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
    "records": "2",
    "page": 1,
    "rows": [
        {
            "id": 2,
            "cell": [
                2,
                "10.5.X.X",
                "C2921/C2951 AC Power Supply",
                "C2921/C2951 AC Power Supply",
                "PWR-2921-51-AC",
                "V02",
                "QCS1528H2BT"
            ]
        },
        {
            "id": 1,
            "cell": [
                1,
                "10.5.X.X",
                "CISCO2951/K9",
                "CISCO2951/K9 chassis, Hw Serial#: FGL153210AY, Hw Revision: 1.1",
                "CISCO2951/K9",
                "V03",
                "FGL153210AY"
            ]
        }
    ]
}
```
