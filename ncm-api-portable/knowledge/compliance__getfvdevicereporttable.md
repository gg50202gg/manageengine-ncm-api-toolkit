# Get FV Device Report Table — NCM REST API

- Category: Compliance
- Endpoint: getFirmVulDeviceReportTable
- Method: GET
- Path: /api/json/ncmcompliance/getFirmVulDeviceReportTable
- Anchor: getfvdevicereporttable
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getfvdevicereporttable

## Description

Retrieves data of devices and their associated counts of firmware vulnerabilities by severity (Critical, Important, Moderate, Low).
Supports filtering by exploit presence and device group for targeted security analysis and reporting.

## Example URL

```
http://localhost:8060/api/json/ncmcompliance/getFirmVulDeviceReportTable?apiKey=********&EXPLOIT=true
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| EXPLOIT | boolean | No | Filters vulnerabilities by exploit available (`true` or `false`). |
| DG_ID | long | No | Device Group ID for filtering devices by group. |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
    "rows": [
        {
            "cell": [
                305,
                "CiscoRouter140.manageenginge.com",
                4,
                72,
                16,
                0
            ]
        },
        {
            "cell": [
                2,
                "10.5.X.X",
                31,
                120,
                173,
                10
            ]
        },
        {
            "cell": [
                4,
                "10.5.X.X",
                31,
                120,
                173,
                10
            ]
        }
    ]
}
```
