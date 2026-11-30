# Operation Audit PDF Report — NCM REST API

- Category: Reports
- Endpoint: NCMReportPDFGenerator
- Method: GET
- Path: /api/json/ncmreports/NCMReportPDFGenerator
- Anchor: operationauditpdfreport
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#operationauditpdfreport

## Description

Generates and exports the Operation Audit Report as a PDF, providing detailed logs and records of operational activities performed on network devices.

## Example URL

```
http://localhost:8060/api/json/ncmreports/NCMReportPDFGenerator?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=OperationAuditReport_RTab&DEVICE_GROUP_ID=12
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| DEVICE_GROUP_ID | long | No | Device Group ID for filtering devices by group. |
| CUSTOMIZE_DATA_VIEWNAME | - | No | Specifies the report tab identifier that determines which report type to generate. Allowed Value: OperationAuditReport_RTab |
| DG_ID | long | No | Device Group ID for which the report is generated. |
| DEVICE_ID | long | No | Resource id of the device |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
""
```
