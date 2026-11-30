# EOL EOS Report Pre Render — NCM REST API

- Category: Reports
- Endpoint: getEOLEOSReportPreRender
- Method: GET
- Path: /api/json/ncmreports/getEOLEOSReportPreRender
- Anchor: eoleosreportprerender
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#eoleosreportprerender

## Description

Retrieves metadata and configuration details required for generating the End-of-Life Status Report. The response includes export URLs for PDF and CSV, report identifiers, device group information, and parameters needed for report generation and export.

## Example URL

```
http://localhost:8060/api/json/ncmreports/getEOLEOSReportPreRender?apiKey=********
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
    "EXPORT_PDF_URL": "/viewpdf/GenerateUserReport_PDF.pdf?&CUSTOMIZE_DATA_VIEWNAME=DeviceEOLReport_RTab",
    "CUSTOMIZE_DATA_VIEWNAME": "DeviceEOLReport_RTab",
    "EXPORT_CSV_URL": "/DeviceEOLReportView.csv?&CUSTOMIZE_DATA_VIEWNAME=DeviceEOLReport_RTab&REPORT_TYPE=CSV&fileName=DeviceEOLReport",
    "PDF_HANDLER_VIEW": "GenerateUserReport_PDF",
    "DG_ID": 1,
    "EXPORT_PDF_LINK": "&CUSTOMIZE_DATA_VIEWNAME=DeviceEOLReport_RTab&DG_ID=",
    "TITLE": "End-of-life Status Report",
    "REPORT_TIME": "Nov 15, 2025 04:48 PM"
}
```
