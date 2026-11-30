# Get Personality Vendor List — NCM REST API

- Category: Settings
- Endpoint: getNewDeviceTemplate
- Method: GET
- Path: /api/json/ncmsettings/getNewDeviceTemplate
- Anchor: getpersonalityvendorlist
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getpersonalityvendorlist

## Description

Get personality and vendor details for creating new device template

## Example URL

```
http://localhost:8060/api/json/ncmsettings/getNewDeviceTemplate?apiKey=********
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
  "promptActionIds": [
    {
      "PROMPTACTIONID": "yesActionId"
    },
    {
      "PROMPTACTIONID": "TransPortWirelessRouterId"
    },
    {
      "PROMPTACTIONID": "nortelPPActionId"
    },
    {
      "PROMPTACTIONID": "necActionId"
    },
    {
      "PROMPTACTIONID": "netscreenActionId"
    }  ],
  "operations": [
    "Startup",
    "Running",
    "Vlan",
    "Interface",
    "Inventory",
    "Vtp",
    "Flash",
    "Ip route",
    "Ip bgp summary",
    "Ip ospf neighbor"
  ],
  "baseTemplates": [
    {
      "displayName": "MiMOMax-T",
      "id": 1
    },
    {
      "displayName": "MiMOMax-P",
      "id": 2
    },
    {
      "displayName": "BlueCoatProxy SGOS Version 6.x",
      "id": 19
    },
    {
      "displayName": "Cisco IOS Router",
      "id": 20
    },
    {
      "displayName": "Cisco IOS Switch",
      "id": 21
    }
  ],
  "categories": [
    "Load Balancer",
    "Switch",
    "Server",
    "Access Point",
    "Router",
    "General",
    "Controller",
    "Firewall"
... (106 lines total)
```
