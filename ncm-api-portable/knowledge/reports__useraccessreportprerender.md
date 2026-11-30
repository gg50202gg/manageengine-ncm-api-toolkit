# User Access Report Pre Render — NCM REST API

- Category: Reports
- Endpoint: getUserAccessReportPreRender
- Method: GET
- Path: /api/json/ncmreports/getUserAccessReportPreRender
- Anchor: useraccessreportprerender
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#useraccessreportprerender

## Description

Retrieves metadata and configuration details required for generating the User Access Report. The response includes export URLs for PDF, report identifiers, and additional parameters to support report generation and export.

## Example URL

```
http://localhost:8060/api/json/ncmreports/getUserAccessReportPreRender?apiKey=********
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |

## Sample response (HTTP 200)

```json
{
    "EXPORT_PDF_URL": "/viewpdf/GenerateUserReport_PDF.pdf?&CUSTOMIZE_DATA_VIEWNAME=UserAccessReport_RTab",
    "CUSTOMIZE_DATA_VIEWNAME": "UserAccessReport_RTab",
    "PDF_HANDLER_VIEW": "GenerateUserReport_PDF",
    "EXPORT_PDF_LINK": "&CUSTOMIZE_DATA_VIEWNAME=UserAccessReport_RTab",
    "TITLE": "User Access Report",
    "REPORT_TIME": "Nov 15, 2025 04:48 PM"
}
```
