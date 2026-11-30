# Get Configuration Conflict Status — NCM REST API

- Category: Dashboard
- Endpoint: getConfigConflictStatus
- Method: GET
- Path: /api/json/ncmdashboard/getConfigConflictStatus
- Anchor: getconfigurationconflictstatus
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/dashboard.html#getconfigurationconflictstatus

## Description

This API provides the current Startup—Running configuration conflict status across all devices. It returns the number of devices that have configuration conflicts, the number without conflicts, and the number that have not yet been backed up. The response also includes label and color data typically used for dashboard visualization, making it useful for both analytics and UI reporting.

## Example URL

```
http://localhost:8060/api/json/ncmdashboard/getConfigConflictStatus?apiKey=********&DG_ID=102&CUSTOMIZE_DATA_VIEWNAME="DetailView"
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| DG_ID | long | yes | ID of the device group |
| CUSTOMIZE_DATA_VIEWNAME | String | No | View name of the report |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
    "Percentage": "false",
    "Conflict": 0,
    "ConflictNA": 12,
    "Color": [
        "#FA5B5A",
        "#46BB7D",
        "#FAAD5A"
    ],
    "Label": "Number of Devices",
    "Data": [
        [
            "Devices with Startup-Running conflict",
            0,
            "#FA5B5A"
        ],
        [
            "Devices without Startup-Running conflict",
            3,
            "#46BB7D"
        ],
        [
            "Not Backed Up",
            12,
            "#FAAD5A"
        ]
    ],
    "Unchanged": 3
}
```
