# Primary Mail Setup Status — NCM REST API

- Category: Settings
- Endpoint: hasPrimaryMailSettings
- Method: GET
- Path: /api/json/ncmsettings/hasPrimaryMailSettings
- Anchor: primarymailsetupstatus
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#primarymailsetupstatus

## Description

Checks whether Mail Configuration is set up or not

## Example URL

```
http://localhost:8060/api/json/ncmsettings/hasPrimaryMailSettings?apiKey=********
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
  "hasMailServerSettings": false
}
```
