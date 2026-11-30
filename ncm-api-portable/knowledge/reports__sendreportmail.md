# Send Report Mail — NCM REST API

- Category: Reports
- Endpoint: sendReportMail
- Method: POST
- Path: /api/json/ncmreports/sendReportMail
- Anchor: sendreportmail
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#sendreportmail

## Description

Sends the specified report as an email to recipient. This API requires authentication and supports a wide range of report types and filters to customize the emailed content.

## Example URL

```
http://localhost:8060/api/json/ncmreports/sendReportMail?apiKey=********&CUSTOMIZE_DATA_VIEWNAME=ConfigChangesReport_RTab&PDF_HANDLER_VIEW=GenerateDGReport_PDF&DEVICE_GROUP_ID=1&TO_ADDRESS=noreply%40zohocorp.com&TIME_DURATION=last_7_days
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| CUSTOMIZE_DATA_VIEWNAME | - | yes | Report identifier. Must match one of the allowed report types |
| PDF_HANDLER_VIEW | String | No | PDF handler view parameter associated with the report. |
| TIME_DURATION | - | No | Preset time range for the report filter. Allowed values: "today", "yesterday", "last_7_days", "last_30_days", "custom". |
| DEVICE_GROUP_ID | long | No | Device Group ID for filtering devices by group. |
| START_TIME | long | No | Start of the custom time range, specified as an epoch timestamp in milliseconds. Only applicable if TIME_DURATION is set to "custom". |
| END_TIME | long | No | End of the custom time range, specified as an epoch timestamp in milliseconds. Only applicable if TIME_DURATION is set to "custom". |
| TO_ADDRESS | - | yes | Recipient's email address. |
| vulReportType | - | No | Vulnerability report type; accepts `vuln`, `ExposedDevices`, or `VersionDist` |
| SEVERITY | - | No | Vulnerability severity filter: accepts comma separated values `critical`, `important`, `moderate`, `low` or `all`. |
| EXPLOIT | boolean | No | Exploit filter (true/false). Applicable for Vulnerability Reports |
| FILTER_VALUE | - | No | Report result filter: `ALL`, `SUCCESS`, `FAILURE`, `NOTSTARTED` |
| CVEID | - | No | CVE identifier |
| FV_SEARCH_KEY | - | No | Search keyword. Used in Firmware vulnerability CVE ID report |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{"statusMsg":"Report emailed successfully","isSuccess":true}
```
