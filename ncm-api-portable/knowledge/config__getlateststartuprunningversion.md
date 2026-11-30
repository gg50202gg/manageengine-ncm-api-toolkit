# Get Latest StartupRunning Version — NCM REST API

- Category: Config
- Endpoint: getStartupRunningVersion
- Method: GET
- Path: /api/json/ncmconfig/getStartupRunningVersion
- Anchor: getlateststartuprunningversion
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/config.html#getlateststartuprunningversion

## Description

This API retrieves the latest Startup and Running configuration version IDs for a specific device.
It indicates whether both configuration types are present in the repository, and returns the respective version numbers if available.

## Example URL

```
http://localhost:8060/api/json/ncmconfig/getStartupRunningVersion?apiKey=********&RESOURCEID=333
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| RESOURCEID | long | yes | Resource id of the device |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
    "Running": 621,
    "Vlan": 623,
    "Startup": 613,
    "isSuccess": true
}
```
