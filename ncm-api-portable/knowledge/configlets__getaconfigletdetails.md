# Get a Configlet Details — NCM REST API

- Category: Configlets
- Endpoint: configletGroupPrereder
- Method: GET
- Path: /api/json/ncmconfiglets/configletGroupPrereder
- Anchor: getaconfigletdetails
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/configlets.html#getaconfigletdetails

## Description

Fetches pre-render details of a configlet group before update. Ensures accurate rendering with all linked configlet information.

## Example URL

```
http://localhost:8060/api/json/ncmconfiglets/configletGroupPrereder?apiKey=********&group_id=1
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| group_id | long | No | ID of the configlet group |

## Sample response (HTTP 200)

```json
{
  "groupName": "SNMP Configlets",
  "groupType": "staticgroup",
  "groupDesc": "",
  "selected_entity_staticgroup": [
    {
      "hostName": "Cisco - SNMP Trap Settings for Access ports",
      "id": 20
    },
    {
      "hostName": "Enable SNMP v1/v2 Cisco",
      "id": 120
    },
    {
      "hostName": "SNMP_Disable",
      "id": 2
    }
  ],
  "groupId": 1,
  "unselected_configletGroups": [],
  "unselected_configlets": [
    {
      "hostName": "AlliedTelesis_87XX_Disable_Change_detection",
      "id": 8
    },
    {
      "hostName": "AlliedTelesis_87XX_Enable_Change_detection",
      "id": 303
    },
    {
      "hostName": "Arista - Copy Cert and Key Files",
      "id": 33
    }
  ],
  "isSuccess": true
}
```
