# Toggle Change Management Profile — NCM REST API

- Category: Change Management
- Endpoint: toggleNotificationRuleStatus
- Method: POST
- Path: /api/json/ncmchange/toggleNotificationRuleStatus
- Anchor: togglechangemanagementprofile
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/change-management.html#togglechangemanagementprofile

## Description

Enables or disables the specified Change Management profile.

## Example URL

```
http://localhost:8060/api/json/ncmchange/toggleNotificationRuleStatus?apiKey=********
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| ruleId | long | yes | Specifies the ID of the Change Management Profile whose status needs to be enabled or disabled. |
| status | boolean | yes | Specifies the status to be set for the Change Management Profile (Enable/Disable). |

## Sample response (HTTP 200)

```json
{"statusMsg":"Status updated successfully","isSuccess":true}
```
