# FV Fix Trend Report Pre Render — NCM REST API

- Category: Reports
- Endpoint: getFvFixTrendReportPreRender
- Method: GET
- Path: /api/json/ncmreports/getFvFixTrendReportPreRender
- Anchor: fvfixtrendreportprerender
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#fvfixtrendreportprerender

## Description

Retrieves metadata and configuration details required for generating the Vulnerability Fix Trend Report. The response includes export URLs for PDF, report identifiers, and other relevant parameters needed for report generation and export.

## Example URL

```
http://localhost:8060/api/json/ncmreports/getFvFixTrendReportPreRender?apiKey=********&DG_ID=101
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| DG_ID | long | No | Device Group ID for filtering devices by group. |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
    "EXPORT_PDF_URL": "/viewpdf/GenerateDGReport_PDF.pdf?&CUSTOMIZE_DATA_VIEWNAME=FvFixTrendReport_RTab",
    "CUSTOMIZE_DATA_VIEWNAME": "FvFixTrendReport_RTab",
    "PDF_HANDLER_VIEW": "GenerateDGReport_PDF",
    "EXPORT_PDF_LINK": "&CUSTOMIZE_DATA_VIEWNAME=FvFixTrendReport_RTab",
    "TITLE": "Vulnerability Fix Trend Report",
    "REPORT_TIME": "Nov 15, 2025 05:24 PM"
}
```
