# Get SNMP Trap Settings — NCM REST API

- Category: Settings
- Endpoint: snmpTrapSettingsPreRender
- Method: GET
- Path: /api/json/ncmsettings/snmpTrapSettingsPreRender
- Anchor: getsnmptrapsettings
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getsnmptrapsettings

## Description

Pre-renders the SNMP Trap settings, allowing a preview of current configuration before updating

## Example URL

```
http://localhost:8060/api/json/ncmsettings/snmpTrapSettingsPreRender?apiKey=********
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |

## Sample response (HTTP 200)

```json
{
  "TRAP_COMMUNITY": "not_to_display",
  "TRAP_MGR_PORT": "162",
  "TRAP_MGR_HOST": "",
  "isSuccess": true
}
```
