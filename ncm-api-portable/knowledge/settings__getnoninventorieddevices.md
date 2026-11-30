# Get Non Inventoried Devices — NCM REST API

- Category: Settings
- Endpoint: getNCMNonInventoriedDevices
- Method: GET
- Path: /api/json/ncmsettings/getNCMNonInventoriedDevices
- Anchor: getnoninventorieddevices
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getnoninventorieddevices

## Description

Retrieves a list of devices detected by NCM that are not yet added to the inventory

## Example URL

```
http://localhost:8060/api/json/ncmsettings/getNCMNonInventoriedDevices?apiKey=********
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |

## Sample response (HTTP 200)

```json
[
  {
    "HOSTNAME": "10.5.X.X",
    "CATEGORY": "Unknown",
    "DEVICETYPE": "Unknown",
    "IPADDRESS": "10.5.X.X",
    "ID": "2",
    "MONAME": "10.5.X.X"
  },
  {
    "HOSTNAME": "10.5.X.X",
    "CATEGORY": "Unknown",
    "DEVICETYPE": "Unknown",
    "IPADDRESS": "10.5.X.X",
    "ID": "301",
    "MONAME": "10.5.X.X"
  }
]
```
