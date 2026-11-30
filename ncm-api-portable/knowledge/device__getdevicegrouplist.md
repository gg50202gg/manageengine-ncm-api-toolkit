# Get Device Group List — NCM REST API

- Category: Device
- Endpoint: getDeviceGroupsList
- Method: GET
- Path: /api/json/ncmdevice/getDeviceGroupsList
- Anchor: getdevicegrouplist
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#getdevicegrouplist

## Description

This API retrieves a concise list of all device groups available.
Use Cases:
- For quick reference, lookup, or mapping of device group IDs to their names.
- When only basic identification (ID and name) of device groups is required, rather than full details.

## Example URL

```
http://localhost:8060/api/json/ncmdevice/getDeviceGroupsList?apiKey=********
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
"dGroups": [
{
"name": "All Devices Group",
"id": 1
},
{
"name": "Backup Failure Group",
"id": 4
},
{
"name": "Chennai Devices Group",
"id": 306
},
{
"name": "Chennai DG",
"id": 307
},
{
"name": "CIS Cisco ASA Group",
"id": 6
},
{
"name": "CIS Cisco IOS Group",
"id": 5
},
{
"name": "Cisco Only Group",
"id": 305
},
{
"name": "CiscoRouter Group",
"id": 2
},
{
"name": "Tenkasi DG",
"id": 308
}
]
}
```
