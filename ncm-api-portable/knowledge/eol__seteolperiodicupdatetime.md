# Set EOL Periodic Update Time — NCM REST API

- Category: EOL
- Endpoint: setEolPeriodicUpdateTime
- Method: POST
- Path: /api/json/ncmeol/setEolPeriodicUpdateTime
- Anchor: seteolperiodicupdatetime
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/eol.html#seteolperiodicupdatetime

## Description

Sets the periodic update time for EOL data synchronization.

## Example URL

```
http://localhost:8060/api/json/ncmeol/setEolPeriodicUpdateTime?apiKey=********
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| newTime | - | yes | Specifies the new time value for updating the EOL periodic synchronization schedule. |

## Sample response (HTTP 200)

```json
{"nextScheduleTime":"Nov 03, 2026 03:00:00","isSuccess":true}
```
