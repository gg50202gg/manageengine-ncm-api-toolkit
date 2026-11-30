# Firmware Vulnerabilities Fix Trend CSV XLSX Report — NCM REST API

- Category: Reports
- Endpoint: exportFVReport
- Method: GET
- Path: /client/api/json/ncmreports/exportFVReport
- Anchor: firmwarevulnerabilitiesfixtrendcsvxlsxreport
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#firmwarevulnerabilitiesfixtrendcsvxlsxreport

## Description

Exports trend data for firmware vulnerability fixes as CSV or XLSX.

## Example URL

```
https://localhost:8060/client/api/json/ncmreports/exportFVReport?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=FvFixTrendCveReport_RTab&DG_ID=&export_type=csv&TIME_DURATION=last_7_days&CVEID=CVE-2022-22827
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| DG_ID | long | No | Device Group ID for filtering devices by group. |
| CUSTOMIZE_DATA_VIEWNAME | - | No | Specifies the report tab identifier that determines which report type to generate. Allowed Values: FvFixTrendReport_RTab, FvFixTrendCveReport_RTab |
| export_type | - | No | File type for export. Allowed values: "csv", "xlsx" |
| CVEID | - | No | The CVE identifier for the report |
| TIME_DURATION | - | No | Preset time range for the report filter. Allowed values: "today", "yesterday", "last_7_days", "last_30_days", "custom". |
| START_TIME | long | No | Start of the custom time range, specified as an epoch timestamp in milliseconds. Only applicable if TIME_DURATION is set to "custom". |
| END_TIME | long | No | End of the custom time range, specified as an epoch timestamp in milliseconds. Only applicable if TIME_DURATION is set to "custom". |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
""
```
