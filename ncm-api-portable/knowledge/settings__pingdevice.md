# Ping Device — NCM REST API

- Category: Settings
- Endpoint: pingCheck
- Method: POST
- Path: /api/json/ncmsettings/pingCheck
- Anchor: pingdevice
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#pingdevice

## Description

Ping the particular device to check its reachability

## Example URL

```
http://localhost:8060/api/json/ncmsettings/pingCheck?apiKey=********&IPADDRESS=xxx.xxx.xx.x
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| IPADDRESS | - | yes | IPAddress of the device which needs to be verified for its reachability |
| fromAddDevice | boolean | No | @Only for UI rendering : Set as 'true', if the request is from "Add Device" page |

## Sample response (HTTP 200)

```json
{
  "PING_STATUS": true
}
```
