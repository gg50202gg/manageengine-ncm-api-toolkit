# Get SNMP Profile List — NCM REST API

- Category: Settings
- Endpoint: getSNMPProfiles
- Method: GET
- Path: /api/json/ncmsettings/getSNMPProfiles
- Anchor: getsnmpprofilelist
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getsnmpprofilelist

## Description

Provides the list of snmp profiles and their unique IDs available

## Example URL

```
http://localhost:8060/api/json/ncmsettings/getSNMPProfiles?apiKey= ********
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
 "profiles": [
 {
 "profileName": "Snmp_Public",
 "profileID": "1"
 },
 {
 "profileName": "Snmp_Test",
 "profileID": "601"
 }
 ]
}
```
