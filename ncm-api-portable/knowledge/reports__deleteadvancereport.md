# Delete Advance Report — NCM REST API

- Category: Reports
- Endpoint: deleteAdvReport
- Method: POST
- Path: /api/json/ncmreports/deleteAdvReport
- Anchor: deleteadvancereport
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#deleteadvancereport

## Description

Deletes one or more advanced reports for network devices. Specify the IDs of the reports to delete.

## Example URL

```
http://localhost:8060/api/json/ncmreports/deleteAdvReport?apiKey=********&report_id=[101,102,103]
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| report_id | JSONArray | No | Array of advanced report IDs to delete. Array size 1—1000 |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{"statusMsg":"Advanced Report(s) deleted successfully","isSuccess":true}
```
