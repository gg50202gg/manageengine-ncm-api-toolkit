# Save FV Cve State Values — NCM REST API

- Category: Compliance
- Endpoint: saveFirmwareVulnerabilityCveStateValues
- Method: POST
- Path: /api/json/ncmcompliance/saveFirmwareVulnerabilityCveStateValues
- Anchor: savefvcvestatevalues
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#savefvcvestatevalues

## Description

Saves or updates the state/status of one or more firmware vulnerabilities (CVEs) for network devices.
This endpoint allows you to set the vulnerability status to values such as "Reported," "Confirmed," "Resolution planned," "Resolved," or "Not applicable" for tracking and remediation workflows.

## Example URL

```
http://localhost:8060/api/json/ncmcompliance/saveFirmwareVulnerabilityCveStateValues?apiKey=********&STATEDETAILS=[{vulid:1099,state:Resolved},{vulid:1843,state:Confirmed}]
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| STATEDETAILS | JSONArray | No | An array of vulnerability state objects. Each object must include. vulid - Unique identifier of the firmware vulnerability state - Vulnerability status. Allowed: `Reported`, `Confirmed`, `Resolution planned`, `Resolved`, `Not applicable` Eg: [ { "vulid": 1099, "state": "Resolved" }, { "vulid": 1843, "state": "Confirmed" } ] |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{"isSuccess":true}
```
