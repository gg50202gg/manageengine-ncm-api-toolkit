# Get Compliance Status — NCM REST API

- Category: Dashboard
- Endpoint: getComplianceStatus
- Method: GET
- Path: /api/json/ncmdashboard/getComplianceStatus
- Anchor: getcompliancestatus
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/dashboard.html#getcompliancestatus

## Description

Returns compliant, violation and not available data for the given rule group along with color code details which is used in compliance report chart

## Example URL

```
http://localhost:8060/api/json/ncmdashboard/getComplianceStatus?apiKey=********&DG_ID=102&CUSTOMIZE_DATA_VIEWNAME="DetailView"
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| DG_ID | long | yes | Identifier of the device group |
| CUSTOMIZE_DATA_VIEWNAME | String | No | View name of the report |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
    "Violation": 1,
    "Percentage": "false",
    "Comp_Data_Not_Available": 1,
    "Color": [
        "#46BB7D",
        "#FA5B5A",
        "#FAAD5A"
    ],
    "Label": "Number of Devices",
    "Data": [
        [
            "Compliant",
            0,
            "#46BB7D"
        ],
        [
            "Violation",
            1,
            "#FA5B5A"
        ],
        [
            "Data Not Available",
            1,
            "#FAAD5A"
        ]
    ],
    "Compliant": 0
}
```
