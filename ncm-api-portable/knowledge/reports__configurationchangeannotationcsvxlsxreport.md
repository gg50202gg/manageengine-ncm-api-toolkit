# Configuration Change Annotation CSV XLSX Report — NCM REST API

- Category: Reports
- Endpoint: NCMReportCSVGenerator
- Method: GET
- Path: /api/json/ncmreports/NCMReportCSVGenerator
- Anchor: configurationchangeannotationcsvxlsxreport
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#configurationchangeannotationcsvxlsxreport

## Description

Generates and exports configuration change annotation CSV/XLSX report

## Example URL

```
http://localhost:8060/api/json/ncmreports/NCMReportCSVGenerator?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=AnnotationReport_RTab&DG_ID=1&exportType=xlsx
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| DG_ID | long | no | Device Group ID for filtering devices by group. |
| CUSTOMIZE_DATA_VIEWNAME | - | No | Specifies the report tab identifier that determines which report type to generate. |
| exportType | - | No | File format of the exported report.Allowed values : csv or xlsx |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
""
```
