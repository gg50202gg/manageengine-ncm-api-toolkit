# Get PAM Task Details — NCM REST API

- Category: PAM
- Endpoint: getSchedule
- Method: GET
- Path: /api/json/pam/getSchedule
- Anchor: getpamtaskdetails
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/pam.html#getpamtaskdetails

## Description

Retrieves the configured PAM task schedule with status, frequency, day, and time details

## Example URL

```
http://localhost:8060/api/json/pam/getSchedule?apiKey=********
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |

## Sample response (HTTP 200)

```json
{"connectionFailureMailAddress":"test@test.com","time_hrs":10,"admin_status":"enabled","repeat_frequency":"daily","schedule_name":"CPSyncSchedule","time_mins":0,"isSuccess":true}
```
