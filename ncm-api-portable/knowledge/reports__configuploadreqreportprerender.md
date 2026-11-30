# Config Upload Req Report Pre Render — NCM REST API

- Category: Reports
- Endpoint: getConfigUploadReqReportPreRender
- Method: GET
- Path: /api/json/ncmreports/getConfigUploadReqReportPreRender
- Anchor: configuploadreqreportprerender
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#configuploadreqreportprerender

## Description

Retrieves metadata and configuration details needed for generating the Configuration Upload Request Report. The response includes export URLs for PDF, report identifiers, and other relevant parameters for report generation and export.

## Example URL

```
http://localhost:8060/api/json/ncmreports/getConfigUploadReqReportPreRender?apiKey=********
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |

## Sample response (HTTP 200)

```json
{
    "EXPORT_PDF_URL": "/viewpdf/GenerateUserReport_PDF.pdf?&CUSTOMIZE_DATA_VIEWNAME=UserUploadRequestReport_RTab",
    "CUSTOMIZE_DATA_VIEWNAME": "UserUploadRequestReport_RTab",
    "PDF_HANDLER_VIEW": "GenerateUserReport_PDF",
    "EXPORT_PDF_LINK": "&CUSTOMIZE_DATA_VIEWNAME=UserUploadRequestReport_RTab",
    "TITLE": "Configuration Upload Request Report",
    "REPORT_TIME": "Nov 15, 2025 04:49 PM"
}
```
