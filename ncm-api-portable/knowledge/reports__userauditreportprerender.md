# User Audit Report Pre Render — NCM REST API

- Category: Reports
- Endpoint: getUserAuditReportPreRender
- Method: GET
- Path: /api/json/ncmreports/getUserAuditReportPreRender
- Anchor: userauditreportprerender
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#userauditreportprerender

## Description

Retrieves metadata and configuration details required for generating the User Audit Report. The response includes export URLs for PDF/CSV, report identifiers, and other parameters to support report generation and export.

## Example URL

```
http://localhost:8060/api/json/ncmreports/getUserAuditReportPreRender?apiKey=********
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |

## Sample response (HTTP 200)

```json
{
    "EXPORT_PDF_URL": "/viewpdf/GenerateDGReport_PDF.pdf?&CUSTOMIZE_DATA_VIEWNAME=UserAuditReportView_RTab",
    "CUSTOMIZE_DATA_VIEWNAME": "UserAuditReportView_RTab",
    "EXPORT_CSV_URL": "/UserAuditReportView_RTab.csv?&CUSTOMIZE_DATA_VIEWNAME=UserAuditReportView_RTab&REPORT_TYPE=CSV&fileName=UserAuditReport",
    "PDF_HANDLER_VIEW": "GenerateDGReport_PDF",
    "EXPORT_PDF_LINK": "&CUSTOMIZE_DATA_VIEWNAME=UserAuditReportView_RTab",
    "TITLE": "User Audit Report",
    "REPORT_TIME": "Nov 15, 2025 04:49 PM"
}
```
