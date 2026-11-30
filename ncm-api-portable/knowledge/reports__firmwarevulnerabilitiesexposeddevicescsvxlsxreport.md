# Firmware Vulnerabilities Exposed Devices CSV XLSX Report — NCM REST API

- Category: Reports
- Endpoint: exportFVReport
- Method: GET
- Path: /api/json/ncmreports/exportFVReport
- Anchor: firmwarevulnerabilitiesexposeddevicescsvxlsxreport
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#firmwarevulnerabilitiesexposeddevicescsvxlsxreport

## Description

Exports data on devices exposed to firmware vulnerabilities as CSV or XLSX.

## Example URL

```
http://localhost:8060/api/json/ncmreports/exportFVReport?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=FirmVulDeviceReport_RTab&SEVERITY=critical,important&vulnReportType=ExposedDevices&export_type=xlsx
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| CUSTOMIZE_DATA_VIEWNAME | - | No | Specifies the report tab identifier that determines which report type to generate. |
| SEVERITY | - | No | Comma-separated list of vulnerability severity levels used to filter results. Allowed values: "critical", "important", "moderate", "low", "all". |
| export_type | - | No | Format of the exported report file. Allowed values: "csv", "xlsx". |
| vulReportType | - | No | Type of firmware vulnerability report to export. Allowed values: "vuln", "ExposedDevices", "VersionDist". |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
""
```
