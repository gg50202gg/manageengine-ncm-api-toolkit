# Get NCM Devices List — NCM REST API

- Category: Device
- Endpoint: getNCMDevicesList
- Method: GET
- Path: /api/json/ncmdevice/getNCMDevicesList
- Anchor: getncmdeviceslist
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#getncmdeviceslist

## Description

This API retrieves the list of devices and device groups that are available for the default-admin. Access to this API is restricted to the "admin" user only. The returned response includes device group information, device IDs and IP addresses, available tags, and configuration groups.

## Example URL

```
http://localhost:8060/api/json/ncmdevice/getNCMDevicesList?apiKey=********
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |

## Sample response (HTTP 200)

```json
{
    "IsDeviceGroupSelected": false,
    "remainingGroup": {
        "1": "All Devices Group",
        "2": "CiscoRouter Group",
        "4": "Backup Failure Group",
        "5": "CIS Cisco IOS Group",
        "6": "CIS Cisco ASA Group",
        "309": "Inactive Devices"
    },
    "ncmseltagIds": {},
    "selectedGroup": {},
    "remainingDevices": {
        "1": "10.5.X.X",
        "2": "10.5.X.X",
        "310": "10.5.X.X",
        "3": "10.5.X.X",
        "4": "10.5.X.X",
        "301": "10.5.X.X",
        "302": "10.5.X.X",
        "303": "10.5.X.X",
        "304": "10.5.X.X",
        "602": "10.5.X.X",
        "305": "10.5.X.X",
        "603": "10.5.X.X",
        "306": "10.5.X.X",
        "307": "10.5.X.X",
        "604": "10.5.X.X",
        "308": "10.5.X.X",
        "605": "10.5.X.X",
        "309": "10.5.X.X"
    },
    "ncmremtagIds": {
        "1": "Chennai",
        "2": "Tenkasi"
    },
    "isSpecificDevice": false,
    "isTagsSelected": false,
    "selectedDevices": {},
    "selectedConfigletGrp": {},
    "remainingConfigletGrp": {}
}
```
