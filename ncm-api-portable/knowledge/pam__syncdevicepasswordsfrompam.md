# Sync Device Passwords from PAM — NCM REST API

- Category: PAM
- Endpoint: sync
- Method: POST
- Path: /api/json/pam/sync
- Anchor: syncdevicepasswordsfrompam
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/pam.html#syncdevicepasswordsfrompam

## Description

Syncs passwords of associated device accounts from NCM to PAM

## Example URL

```
http://localhost:8060/api/json/pam/sync?apiKey=********
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |

## Sample response (HTTP 200)

```json
{"statusMsg":"Sync initiated with PAM360. Please navigate to Action > View Sync Report for details.","isSuccess":true}
```
