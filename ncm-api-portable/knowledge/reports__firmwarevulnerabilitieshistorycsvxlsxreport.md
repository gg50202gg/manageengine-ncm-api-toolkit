# Firmware Vulnerabilities History CSV XLSX Report — NCM REST API

- Category: Reports
- Endpoint: exportFVReport
- Method: GET
- Path: /api/json/ncmreports/exportFVReport
- Anchor: firmwarevulnerabilitieshistorycsvxlsxreport
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#firmwarevulnerabilitieshistorycsvxlsxreport

## Description

Exports firmware vulnerability history data as CSV or XLSX.

## Example URL

```
http://localhost:8060/api/json/ncmreports/exportFVReport?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=FvDeviceVulnHistoryReport_RTab&DG_ID=50&export_type=xlsx
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| CUSTOMIZE_DATA_VIEWNAME | - | No | Specifies the report tab identifier that determines which report type to generate. |
| DG_ID | long | No | Device Group ID for filtering devices by group. |
| export_type | - | No | Format of the exported report file. Allowed values: "csv", "xlsx". |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
""
```
