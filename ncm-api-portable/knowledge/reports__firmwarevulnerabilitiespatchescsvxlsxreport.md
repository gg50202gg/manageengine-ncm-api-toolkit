# Firmware Vulnerabilities Patches CSV XLSX Report — NCM REST API

- Category: Reports
- Endpoint: exportFVReport
- Method: GET
- Path: /api/json/ncmreports/exportFVReport
- Anchor: firmwarevulnerabilitiespatchescsvxlsxreport
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#firmwarevulnerabilitiespatchescsvxlsxreport

## Description

Exports firmware vulnerability patch data as CSV or XLSX.

## Example URL

```
http://localhost:8060/api/json/ncmreports/exportFVReport?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=FvVulnPatchesReport_RTab&DG_ID=17101&export_type=csv&EXPLOIT=false&SEVERITY=all
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| CUSTOMIZE_DATA_VIEWNAME | - | NO | Specifies the report tab identifier that determines which report type to generate. |
| DG_ID | long | No | Device Group ID for filtering devices by group. |
| export_type | - | No | Format of the exported report file. Allowed values: "csv", "xlsx". |
| SEVERITY | - | No | Comma-separated list of vulnerability severity levels used to filter results. Allowed values: "critical", "important", "moderate", "low", "all". |
| EXPLOIT | boolean | No | Indicates whether to filter results by exploit status (true to include only exploited, false otherwise). |
| export_type | - | No | Format of the exported report file. Allowed values: "csv", "xlsx". |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
""
```
