# Config Changes PDF Reports — NCM REST API

- Category: Reports
- Endpoint: NCMReportPDFGenerator
- Method: GET
- Path: /api/json/ncmreports/NCMReportPDFGenerator
- Anchor: configchangespdfreports
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#configchangespdfreports

## Description

Generates and exports PDF reports for configuration changes report related to device configuration changes within your network.

## Example URL

```
http://localhost:8060/api/json/ncmreports/NCMReportPDFGenerator?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=ConfigChangesReport_RTab&TIME_DURATION=custom&START_TIME=1700000000000&END_TIME=1700600000000&DEVICE_ID=305
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| DEVICE_GROUP_ID | long | No | Device Group ID for filtering devices by group. |
| CUSTOMIZE_DATA_VIEWNAME | - | No | Specifies the report tab identifier that determines which report type to generate. |
| DG_ID | long | No | Device Group ID for which the report is generated. |
| TIME_DURATION | - | No | Preset time range for the report filter. Allowed values: "today", "yesterday", "last_7_days", "last_30_days", "custom". |
| START_TIME | long | No | Start of the custom time range, specified as an epoch timestamp in milliseconds. Only applicable if TIME_DURATION is set to "custom". |
| END_TIME | long | No | End of the custom time range, specified as an epoch timestamp in milliseconds. Only applicable if TIME_DURATION is set to "custom". |
| DEVICE_ID | long | No | Resource id of the device |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
""
```
