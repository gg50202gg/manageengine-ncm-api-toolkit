# Delete Custom Report — NCM REST API

- Category: Reports
- Endpoint: deleteCustomReport
- Method: POST
- Path: /api/json/ncmreports/deleteCustomReport
- Anchor: deletecustomreport
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#deletecustomreport

## Description

Delete Custom Report

## Example URL

```
http://localhost:8060/api/json/ncmreports/deleteCustomReport?apiKey=********&REPORTID=[101,102,103]
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| REPORTID | JSONArray | No | Unique identifier for the custom report. |

## Sample response (HTTP 200)

```json
{"statusMsg":"Report has been successfully deleted","isSuccess":true}
```
