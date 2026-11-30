# Configuration Review PDF Report — NCM REST API

- Category: Reports
- Endpoint: NCMReportPDFGenerator
- Method: GET
- Path: /api/json/ncmreports/NCMReportPDFGenerator
- Anchor: configurationreviewpdfreport
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#configurationreviewpdfreport

## Description

Generates PDF for Configuration compliance review.

## Example URL

```
http://localhost:8060/api/json/ncmreports/NCMReportPDFGenerator?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=PCIReviewReport_RTab
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| CUSTOMIZE_DATA_VIEWNAME | - | No | Specifies the report tab identifier that determines which report type to generate. |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
""
```
