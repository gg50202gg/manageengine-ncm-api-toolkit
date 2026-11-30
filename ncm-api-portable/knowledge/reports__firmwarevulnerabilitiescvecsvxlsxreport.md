# Firmware Vulnerabilities CVE CSV XLSX Report — NCM REST API

- Category: Reports
- Endpoint: exportFVReport
- Method: GET
- Path: /api/json/ncmreports/exportFVReport
- Anchor: firmwarevulnerabilitiescvecsvxlsxreport
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#firmwarevulnerabilitiescvecsvxlsxreport

## Description

Exports firmware CVE report data as CSV or XLSX.

## Example URL

```
http://localhost:8060/api/json/ncmreports/exportFVReport?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=FirmVulCveReport_RTab&CVEID=CVE-2024-1234&export_type=csv
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| CUSTOMIZE_DATA_VIEWNAME | - | No | Specifies the report tab identifier that determines which report type to generate. |
| CVEID | - | No | The CVE identifier to filter the report data. |
| export_type | - | No | Format of the exported report file. Allowed values: "csv", "xlsx". |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
""
```
