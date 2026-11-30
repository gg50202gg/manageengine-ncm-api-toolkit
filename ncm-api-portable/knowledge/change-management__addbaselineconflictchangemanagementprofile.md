# Add BaseLine Conflict Change Management Profile — NCM REST API

- Category: Change Management
- Endpoint: addNotificationRule
- Method: POST
- Path: /api/json/ncmchange/addNotificationRule
- Anchor: addbaselineconflictchangemanagementprofile
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/change-management.html#addbaselineconflictchangemanagementprofile

## Description

Adds a new Change Management profile for the Baseline Conflict event type with the specified configuration, filter criteria, and associated template.

## Example URL

```
http://localhost:8060/api/json/ncmchange/addNotificationRule?apiKey=********
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| triggers | JSONObject | yes | Specifies the event triggers that determine when the Change Management Profile should be executed. |
| eventType | - | yes | Specifies the event type for which the Change Management profile should be triggered. |
| isEdit | boolean | No | Specifies whether the Change Management profile is being updated (true) or newly created (false). |
| ruleId | long | No | Specifies the ID of the existing Change Management profile to be updated. |
| ruleName | - | No | Specifies the name of the Change Management profile. |
| description | - | No | Specifies the description of the Change Management profile. |
| filter_type | - | yes | Specifies the filter type used to select devices or device groups for the Change Management profile. |
| filter_id | long | No | Specifies the ID of the selected filter used to identify the devices associated with the Change Management profile. |
| selected_ids | JSONArray | No | Selected resources or device groups |
| actionIds | JSONArray | No | Specifies the list of template IDs to be associated with the Change Management profile. |

## Sample response (HTTP 200)

```json
{
    "statusMsg": "Profile has been added successfully.", "isSuccess": true
}
```
