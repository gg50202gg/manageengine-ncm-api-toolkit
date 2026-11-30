# Unblock Syslog Blocked Ips — NCM REST API

- Category: Settings
- Endpoint: removeSysLogBlocedHosts
- Method: POST
- Path: /api/json/ncmsettings/removeSysLogBlocedHosts
- Anchor: unblocksyslogblockedips
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#unblocksyslogblockedips

## Description

Unblocks the devices so that their syslog messages can be processed for information

## Example URL

```
http://localhost:8060/api/json/ncmsettings/removeSysLogBlocedHosts?apiKey=********&HOSTID=[101,102,103]
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| HOSTID | JSONArray | yes | List of device's Ids that needs to be unblocked |

## Sample response (HTTP 200)

```json
{
  "statusMsg": "Selected hosts removed from blocked list successfully.",
  "isSuccess": true
}
```
