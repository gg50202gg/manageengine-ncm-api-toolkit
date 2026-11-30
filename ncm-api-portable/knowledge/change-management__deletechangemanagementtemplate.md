# Delete Change Management Template — NCM REST API

- Category: Change Management
- Endpoint: deleteNotificationAction
- Method: POST
- Path: /api/json/ncmchange/deleteNotificationAction
- Anchor: deletechangemanagementtemplate
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/change-management.html#deletechangemanagementtemplate

## Description

Deletes the specified Change Management template.

## Example URL

```
http://localhost:8060/api/json/ncmchange/deleteNotificationAction?apiKey=********
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| actionIds | JSONArray | yes | Specifies the list of change management template IDs to be deleted. |

## Sample response (HTTP 200)

```json
{"statusMsg":"Template(s) deleted successfully.","isSuccess":true}
```
