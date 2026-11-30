# Schedule PAM Tasks — NCM REST API

- Category: PAM
- Endpoint: schedule
- Method: POST
- Path: /api/json/pam/schedule
- Anchor: schedulepamtasks
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/pam.html#schedulepamtasks

## Description

Schedules PAM tasks with configurable status, frequency, day, and time.

## Example URL

```
http://localhost:8060/api/json/pam/schedule?apiKey=********&admin_status=true&repeat_frequency=daily&day_of_week=0&day_of_month=0&time_hrs=10&time_mins=30&connection_mail_address=test@test.com
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| admin_status | - | yes | Defines whether the task is enabled (true) or disabled (false) |
| repeat_frequency | - | No | Specifies the repeat frequency (e.g., daily, weekly, monthly) |
| day_of_week | int | No | Day of the week for weekly tasks |
| day_of_month | int | No | Day of the month for monthly tasks (1-31) |
| time_hrs | int | No | Hour of the day (0-23) when the task should occur. |
| time_mins | int | No | Minute of the hour (0-59) when the task should occur. |
| connection_mail_address | - | No | Email address to notify if the scheduled sync fails |

## Sample response (HTTP 200)

```json
{"isSuccess":"true"}
```
