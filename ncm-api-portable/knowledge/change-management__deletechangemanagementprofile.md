# Delete Change Management Profile — NCM REST API

- Category: Change Management
- Endpoint: deleteNotificationRule
- Method: POST
- Path: /api/json/ncmchange/deleteNotificationRule
- Anchor: deletechangemanagementprofile
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/change-management.html#deletechangemanagementprofile

## Description

Deletes the specified Change Management profile.

## Example URL

```
http://localhost:8060/api/json/ncmchange/deleteNotificationRule?apiKey=********
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| ruleIds | JSONArray | yes | Specifies the list of rule IDs to be deleted from the Change Management profile. |

## Sample response (HTTP 200)

```json
{
    "statusMsg": "Profile has been added successfully.", "isSuccess": true
}
```
