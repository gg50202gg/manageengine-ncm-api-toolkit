# Show Custom Report Details — NCM REST API

- Category: Reports
- Endpoint: showCustomReportDetails
- Method: GET
- Path: /api/json/ncmreports/showCustomReportDetails
- Anchor: showcustomreportdetails
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#showcustomreportdetails

## Description

Retrieves the result column's data for an existing hardware custom report.

## Example URL

```
http://localhost:8060/api/json/ncmreports/showCustomReportDetails?apiKey=********&REPORTID=101
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| REPORTID | long | yes | Unique identifier for the custom report. |

## Sample response (HTTP 200)

```json
{
    "page": 1,
    "rows": [
        {
            "id": 605,
            "cell": [
                605,
                "10.5.X.X",
                0,
                0,
                0,
                0
            ]
        },
        {
            "id": 602,
            "cell": [
                602,
                "10.5.X.X",
                0,
                0,
                0,
                0
            ]
        },
        {
            "id": 302,
            "cell": [
                302,
                "10.5.X.X",
                0,
                0,
                0,
                0
            ]
        },
        {
            "id": 305,
            "cell": [
                305,
                "CiscoRouter140.manageenginge.com",
                18,
                64,
                1,
                52
            ]
        },
        {
            "id": 4,
            "cell": [
                4,
                "10.5.X.X",
                30,
                75,
                1,
                29
            ]
        },
        {
            "id": 306,
... (170 lines total)
```
