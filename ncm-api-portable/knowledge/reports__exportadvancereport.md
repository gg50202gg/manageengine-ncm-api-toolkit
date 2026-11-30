# Export Advance Report — NCM REST API

- Category: Reports
- Endpoint: exportAdvReport
- Method: GET
- Path: /api/json/ncmreports/exportAdvReport
- Anchor: exportadvancereport
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#exportadvancereport

## Description

Exports the specified advanced report in the desired file format.

## Example URL

```
http://localhost:8060/api/json/ncmreports/exportAdvReport?apiKey=********&report_id=101&export_type=xlsx
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| report_id | long | yes | Identifier of the advanced report to export (must be provided). |
| export_type | - | No | Export format to use: "xlsx", "csv", or "pdf". |

## Sample response (HTTP 200)

```json
""
```
