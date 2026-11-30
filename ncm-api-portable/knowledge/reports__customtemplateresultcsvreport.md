# Custom Template Result CSV Report — NCM REST API

- Category: Reports
- Endpoint: NCMReportCSVGenerator
- Method: GET
- Path: /api/json/ncmreports/NCMReportCSVGenerator
- Anchor: customtemplateresultcsvreport
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#customtemplateresultcsvreport

## Description

Generates and exports the results of configlet execution as a CSV.

## Example URL

```
http://localhost:8060/api/json/ncmreports/NCMReportCSVGenerator?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=CustomTemplateResultView&EXECUTION_ID=301
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| EXECUTION_ID | long | yes | Unique identifier of the configlet execution whose details are to be retrieved. |
| CUSTOMIZE_DATA_VIEWNAME | - | No | Specifies the report tab identifier that determines which report type to generate. Allowed Values: CustomTemplateResultView, RestApiCustomTemplateResultView |
| RESOURCE_ID | long | No | Resource id of the device |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
""
```
