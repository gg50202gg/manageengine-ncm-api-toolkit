# Stop Cve Search Tool — NCM REST API

- Category: Compliance
- Endpoint: stopCveSearchTool
- Method: GET
- Path: /api/json/ncmcompliance/stopCveSearchTool
- Anchor: stopcvesearchtool
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#stopcvesearchtool

## Description

This Api cancels any ongoing search operation started via the CVE search tool

## Example URL

```
http://localhost:8060/api/json/ncmcompliance/stopCveSearchTool?apiKey=********
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{"isSuccess":true,"msg":"Search is stopped"}
```
