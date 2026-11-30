# Delete Schedule Audit — NCM REST API

- Category: Settings
- Endpoint: deleteScheduleAudit
- Method: POST
- Path: /api/json/ncmsettings/deleteScheduleAudit
- Anchor: deletescheduleaudit
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#deletescheduleaudit

## Description

Deletes a specific schedule audit entry

## Example URL

```
http://localhost:8060/api/json/ncmsettings/deleteScheduleAudit?apiKey=********&AUDIT_ID=[101,102,103]
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| AUDIT_ID | JSONArray | No | Unique identifier of the schedule audit to be deleted. |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
  "statusMsg": "The selected schedule audit records have been deleted successfully",
  "isSuccess": true
}
```
