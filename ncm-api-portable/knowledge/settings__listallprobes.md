# List All Probes — NCM REST API

- Category: Settings
- Endpoint: ncmeeListProbes
- Method: GET
- Path: /api/json/ncmsettings/ncmeeListProbes
- Anchor: listallprobes
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#listallprobes

## Description

Fetches the list of all probes configured including their names and basic connection details.

## Example URL

```
http://localhost:8060/api/json/ncmsettings/ncmeeListProbes?apiKey=********
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |

## Sample response (HTTP 200)

```json
{"probeList":{"TestProbe":{"displayName":"TestProbe","status":true}}}
```
