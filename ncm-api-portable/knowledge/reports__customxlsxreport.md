# Custom XLSX Report — NCM REST API

- Category: Reports
- Endpoint: NCMReportXLSGenerator
- Method: GET
- Path: /api/json/ncmreports/NCMReportXLSGenerator
- Anchor: customxlsxreport
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#customxlsxreport

## Description

Generates and exports the results of a Custom Hardware Inventory Report or Compliance Report, created from scratch.
This API allows users to handpick devices or device groups and select specific columns or compliance options for their report. Report will be exported in XLSX format.

## Example URL

```
http://localhost:8060/api/json/ncmreports/NCMReportXLSGenerator?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=CustomReports_RTab&REPORTID=5
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| REPORTID | long | yes | Unique identifier for the custom report. |
| CUSTOMIZE_DATA_VIEWNAME | - | No | Specifies the report tab identifier that determines which report type to generate. Allowed Value: CustomReports_RTab |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
""
```
