# Configuration Report Pre Render — NCM REST API

- Category: Reports
- Endpoint: getPCIReportPreRender
- Method: GET
- Path: /api/json/ncmreports/getPCIReportPreRender
- Anchor: configurationreportprerender
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#configurationreportprerender

## Description

Retrieves metadata for the Configuration Review compliance report, including export URLs and report configuration information. Optionally accepts a device group filter for context.

## Example URL

```
http://localhost:8060/api/json/ncmreports/getPCIReportPreRender?apiKey=********&DG_ID=101
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| DG_ID | long | No | Device Group ID for filtering devices by group. |

## Sample response (HTTP 200)

```json
{
    "EXPORT_PDF_URL": "/viewpdf/NCMConfigurationReviewReportView.pdf",
    "CUSTOMIZE_DATA_VIEWNAME": "ConfigurationReviewReport_RTab",
    "EXPORT_CSV_URL": "/viewpdf/NCMConfigurationReviewReportView.pdf",
    "PDF_HANDLER_VIEW": "GenerateDGReport_PDF",
    "EXPORT_PDF_LINK": "&CUSTOMIZE_DATA_VIEWNAME=ConfigurationReviewReport_RTab",
    "TITLE": "Configuration Review Report",
    "REPORT_TIME": "Nov 15, 2025 03:41 PM"
}
```
