# Get Discovery Summary — NCM REST API

- Category: Settings
- Endpoint: getDiscoverySummary
- Method: GET
- Path: /api/json/ncmsettings/getDiscoverySummary
- Anchor: getdiscoverysummary
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getdiscoverysummary

## Description

Provides a summary of the discovery results

## Example URL

```
http://localhost:8060/api/json/ncmsettings/getDiscoverySummary?apiKey=********&profileId=101
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| profileId | long | yes | Unique ID of the discovery profile for which the summary data is to be fetched |

## Sample response (HTTP 200)

```json
{
  "profileName": "Profile_2025_11_04_12_07_42",
  "processed": 1,
  "total": 1,
  "success": 1,
  "failure": 0,
  "yetToAdd": 0
}
```
