# Discovery PDF Report — NCM REST API

- Category: Reports
- Endpoint: NCMReportPDFGenerator
- Method: GET
- Path: /api/json/ncmreports/NCMReportPDFGenerator
- Anchor: discoverypdfreport
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#discoverypdfreport

## Description

Generates discovery report as a PDF.

## Example URL

```
http://localhost:8060/api/json/ncmreports/NCMReportPDFGenerator?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=DiscoveryReport_RTab&PROFILE_ID=4001
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| PROFILE_ID | long | yes | Specifies the report tab identifier that determines which report type to generate. Example: DiscoveryReport_RTab |
| CUSTOMIZE_DATA_VIEWNAME | - | No | Specifies the report tab identifier that determines which report type to generate. Allowed Value : DiscoveryReport_RTab |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
""
```
