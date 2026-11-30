# FV Daily Trend Graph Data — NCM REST API

- Category: Reports
- Endpoint: getFVDailyTrendGraphData
- Method: GET
- Path: /api/json/ncmreports/getFVDailyTrendGraphData
- Anchor: fvdailytrendgraphdata
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#fvdailytrendgraphdata

## Description

Returns graph data for daily trends of device vulnerabilities by CVE. The data is suitable for visualization, showing changes in counts of total and fixed vulnerabilities over time.

## Example URL

```
http://localhost:8060/api/json/ncmreports/getFVDailyTrendGraphData?apiKey=********&CVEID=CVE-2025-20151&TIME_DURATION=custom&START_TIME=1700000000000&END_TIME=1700600000000
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| CVEID | - | No | CVE identifier |
| TIME_DURATION | - | No | Preset time range for the report filter. Allowed values: `"today"`, `"yesterday"`, `"last_7_days"`, `"last_30_days"`, `"custom"`. |
| START_TIME | long | No | Start of the custom time range, specified as an epoch timestamp in milliseconds. Only applicable if `TIME_DURATION` is `"custom"`. |
| END_TIME | long | No | End of the custom time range, specified as an epoch timestamp in milliseconds. Only applicable if `TIME_DURATION` is `"custom"`. |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
    "data": [
        {
            "seriesname": "Total Vulnerabilities Count",
            "data": [
                [
                    [
                        1762713010006,
                        2096
                    ],
                    [
                        1762799410036,
                        2096
                    ],
                    [
                        1762885810054,
                        1428
                    ],
                    [
                        1762972210003,
                        1428
                    ],
                    [
                        1763058610039,
                        1428
                    ],
                    [
                        1763145010033,
                        1428
                    ]
                ]
            ],
            "type": "area"
        },
        {
            "seriesname": "Fixed Vulnerabilities Count",
            "data": [
                [
                    [
                        1762713010006,
                        668
                    ],
                    [
                        1762799410036,
                        668
                    ],
                    [
                        1762885810054,
                        0
                    ],
                    [
                        1762972210003,
                        0
                    ],
                    [
                        1763058610039,
                        0
                    ],
                    [
                        1763145010033,
... (68 lines total)
```
