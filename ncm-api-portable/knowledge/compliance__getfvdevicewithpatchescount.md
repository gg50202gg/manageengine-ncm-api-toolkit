# Get FV Device With Patches Count — NCM REST API

- Category: Compliance
- Endpoint: getFirmVulnDevicesWithPatchesCount
- Method: GET
- Path: /api/json/ncmcompliance/getFirmVulnDevicesWithPatchesCount
- Anchor: getfvdevicewithpatchescount
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getfvdevicewithpatchescount

## Description

Returns counts and group information for devices with available patches for firmware vulnerabilities. The response includes the total number of devices with patches, counts of high vulnerability devices with patches, total vulnerabilities with patches, and device group metadata for further analysis.

## Example URL

```
http://localhost:8060/api/json/ncmcompliance/getFirmVulnDevicesWithPatchesCount?apiKey=********
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
    "deviceCountWithPatches": 10,
    "IsDeviceGroupSelected": false,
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
... (337 lines total)
```
