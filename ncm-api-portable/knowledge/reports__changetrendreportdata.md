# Change Trend Report Data — NCM REST API

- Category: Reports
- Endpoint: getChangeTrendReport
- Method: GET
- Path: /api/json/ncmreports/getChangeTrendReport
- Anchor: changetrendreportdata
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#changetrendreportdata

## Description

Retrieves details on the number of configuration changes performed on device configurations within a particular period. The response captures both the quantity and the mode of configuration changes—indicating whether changes were made through Network Configuration Manager or directly from outside the application. Results are grouped and displayed based on device group selection.

## Example URL

```
http://localhost:8060/api/json/ncmreports/getChangeTrendReport?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=ConfigChangeTrendReport_RTab
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| CUSTOMIZE_DATA_VIEWNAME | String | No | Specifies the report tab identifier that determines which report type to generate. |
| DG_ID | long | No | Device Group ID for filtering devices by group. |
| deviceId | long | No | Device ID for narrowing results to a specific device. |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
    "yaxis": "Count",
    "dataset": [
        {
            "seriesname": "Authorized",
            "data": [
                [
                    1762686137339,
                    0
                ],
                [
                    1762772537339,
                    0
                ],
                [
                    1762858937339,
                    0
                ],
                [
                    1762945337339,
                    0
                ],
                [
                    1763031737339,
                    0
                ],
                [
                    1763118137339,
                    0
                ],
                [
                    1763204537339,
                    0
                ]
            ],
            "yaxiscolumnorder": [
                0
            ]
        },
        {
            "seriesname": "Unauthorized",
            "data": [
                [
                    1762686137339,
                    0
                ],
                [
                    1762772537339,
                    0
                ],
                [
                    1762858937339,
                    0
                ],
                [
                    1762945337339,
                    0
                ],
                [
                    1763031737339,
... (77 lines total)
```
