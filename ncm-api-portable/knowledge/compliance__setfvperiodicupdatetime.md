# Set FV Periodic Update Time — NCM REST API

- Category: Compliance
- Endpoint: setFirmwareVulnerabilityPeriodicUpdateTime
- Method: POST
- Path: /api/json/ncmcompliance/setFirmwareVulnerabilityPeriodicUpdateTime
- Anchor: setfvperiodicupdatetime
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#setfvperiodicupdatetime

## Description

Sets the scheduled periodic update time for firmware vulnerability data synchronization.

## Example URL

```
http://localhost:8060/api/json/ncmcompliance/setFirmwareVulnerabilityPeriodicUpdateTime?apiKey=********&newTime=03:04:00
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| newTime | - | yes | Scheduled update time (format: `HrsMinSec`). E.g., `03:04:00` for 3:04:00 AM. |

## Sample response (HTTP 200)

```json
{"nextScheduleTime":"Nov 16, 2025 03:04:00","isSuccess":true}
```
