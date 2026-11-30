# Check DNS Resolution Status — NCM REST API

- Category: Settings
- Endpoint: checkDNSName
- Method: POST
- Path: /api/json/ncmsettings/checkDNSName
- Anchor: checkdnsresolutionstatus
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#checkdnsresolutionstatus

## Description

Checks whether DNS is Resolved or Not for the device

## Example URL

```
http://localhost:8060/api/json/ncmsettings/checkDNSName?apiKey= ********&IPADDRESS=xxx.xxx.xx.x
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| IPADDRESS | - | yes | IPAddress of the device |

## Sample response (HTTP 200)

```json
{
 "resolved": true
}
```
