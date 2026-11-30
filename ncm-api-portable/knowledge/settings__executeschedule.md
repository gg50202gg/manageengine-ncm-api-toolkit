# Execute Schedule — NCM REST API

- Category: Settings
- Endpoint: runSchedule
- Method: POST
- Path: /api/json/ncmsettings/runSchedule
- Anchor: executeschedule
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#executeschedule

## Description

Execute a particular schedule manually

## Example URL

```
http://localhost:8060/api/json/ncmsettings/runSchedule?apiKey=********&scheduleIds=[101,102,103]
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| scheduleIds | JSONArray | yes | Unique Id of the schedule that needs to executed |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
  "statusMsg": "Selected task will run shortly. Please go to Schedule Audit to check the results",
  "isSuccess": true
}
```
