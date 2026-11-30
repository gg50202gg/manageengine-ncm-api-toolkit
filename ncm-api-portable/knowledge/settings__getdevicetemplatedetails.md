# Get Device Template Details — NCM REST API

- Category: Settings
- Endpoint: getDeviceTemplateDetails
- Method: GET
- Path: /api/json/ncmsettings/getDeviceTemplateDetails
- Anchor: getdevicetemplatedetails
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getdevicetemplatedetails

## Description

Retrieves detailed information about a specific device template allowing preview before actual changes

## Example URL

```
http://localhost:8060/api/json/ncmsettings/getDeviceTemplateDetails?apiKey=********&DEVICETEMPLATEID=101
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| DEVICETEMPLATEID | long | yes | Unique identifier of the device template. |
| IS_CLONE | boolean | No | Flag indicating whether the device template is a cloned one or not |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
  "template": [
    {
      "isMultiConfigTemplate": false,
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
      "DESCRIPTION": "",
      "displayName": "Cisco Catalyst Switch",
      "OSTYPE": "[NA]",
      "TEMPLATENAME": "Cisco_Catalyst_Switch",
      "DEVICETEMPLATEID": 906
    }
  ],
  "isMultiConfigTemplate": false,
  "displayName": "Cisco Catalyst Switch",
  "sysOid": [],
  "PERSONALITYNAME": "CiscoSwitch",
  "VENDORNAME": "Cisco",
  "DEVICETEMPLATEID": 906,
  "LOGGING_LEVEL": "notifications,informational,debugging",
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
  "VENDORID": 1,
  "protocolCombination": [
    {
      "protocol": "SSH/TELNET",
      "devProtId": [1517, 1518],
      "protocolIds": "ssh_telnet"
    }
  ],
  "BASETEMPLATEID": 21,
  "personality": [
    {
      "PERSONALITYNAME": "CiscoSwitch",
      "PERSONALITYID": 1
    }
  ],
  "vendor": [
    {
      "VENDORID": 1,
... (147 lines total)
```
