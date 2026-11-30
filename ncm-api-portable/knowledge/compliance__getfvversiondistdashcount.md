# Get FV Version Dist Dash Count — NCM REST API

- Category: Compliance
- Endpoint: getFirmVulnVersionDistDashCount
- Method: GET
- Path: /api/json/ncmcompliance/getFirmVulnVersionDistDashCount
- Anchor: getfvversiondistdashcount
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getfvversiondistdashcount

## Description

Returns counts and grouping information for firmware vulnerabilities distributed by OS version. The response includes the total number of vulnerabilities, affected devices, and exploitable vulnerabilities, along with device group metadata.

## Example URL

```
http://localhost:8060/api/json/ncmcompliance/getFirmVulnVersionDistDashCount?apiKey=********
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
    "IsDeviceGroupSelected": false,
    "vulCount": 1217,
    "LoginId": 24307,
    "GROUPS": [
        {
            "value": "All Devices Group",
            "key": "1",
            "selected": false
        },
        {
            "value": "Backup Failure _Group",
            "key": "4",
            "selected": false
        },
        {
            "value": "Branch Devices ",
            "key": "15903",
            "selected": false
        },
        {
            "value": "CIS Cisco ASA Group",
            "key": "14102",
            "selected": false
        },
        {
            "value": "CIS Cisco IOS Group",
            "key": "14101",
            "selected": false
        },
        {
            "value": "Cisco Test ",
            "key": "9301",
            "selected": false
        },
        {
            "value": "CiscoGroup",
            "key": "4201",
            "selected": false
        },
        {
            "value": "CiscoRouter Group",
            "key": "2",
            "selected": false
        },
        {
            "value": "CiscoSwitch Group",
            "key": "3",
            "selected": false
        },
        {
            "value": "Compliance Group",
            "key": "13501",
            "selected": false
        },
        {
            "value": "Core Devices",
            "key": "15904",
            "selected": false
        },
... (336 lines total)
```
