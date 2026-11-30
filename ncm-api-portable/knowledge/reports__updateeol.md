# Update EOL — NCM REST API

- Category: Reports
- Endpoint: updateEOL
- Method: POST
- Path: /api/json/ncmreports/updateEOL
- Anchor: updateeol
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#updateeol

## Description

Used to synchronize End-of-Life (EOL) data with the NCM data center. This API requires authentication and is throttled to allow only 3 requests per minute per application server; after reaching the limit, further attempts are locked for 3 minutes.

## Example URL

```
http://localhost:8060/api/json/ncmreports/updateEOL?apiKey=********
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{"EOLGeneratedTime":"Nov 15, 2025 04:59 PM","isSuccess":true}
```
