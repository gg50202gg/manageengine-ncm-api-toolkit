# Config Changes Status Data — NCM REST API

- Category: Reports
- Endpoint: getconfigChangesStatus
- Method: GET
- Path: /api/json/ncmreports/getconfigChangesStatus
- Anchor: configchangesstatusdata
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#configchangesstatusdata

## Description

Retrieves a summary of devices with and without configuration changes within the specified device group. The response includes counts, labels, color codes for charting, and grouped data for visualization and reporting.

## Example URL

```
http://localhost:8060/api/json/ncmreports/getconfigChangesStatus?apiKey=********&DG_ID=101
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| DG_ID | long | yes | Device Group ID for filtering devices by group. |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
    "DEVICES_WITH_CHANGES": 0,
    "Percentage": "false",
    "Color": [
        "#F4F40B",
        "#46BB7D"
    ],
    "Label": "Number of Devices",
    "DEVICES_WITHOUT_CHANGES": 1,
    "Data": [
        [
            "Devices with Configuration Changes",
            0,
            "#F4F40B"
        ],
        [
            "Devices without Configuration Changes",
            1,
            "#46BB7D"
        ]
    ]
}
```
