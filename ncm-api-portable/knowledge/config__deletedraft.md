# Delete Draft — NCM REST API

- Category: Config
- Endpoint: deleteDraft
- Method: POST
- Path: /api/json/ncmconfig/deleteDraft
- Anchor: deletedraft
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/config.html#deletedraft

## Description

Deletes one or more draft configurations

## Example URL

```
http://localhost:8060/api/json/ncmconfig/deleteDraft?apiKey=********&DRAFT_ID=[302,303]
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| DRAFT_ID | JSONArray | No | List of unique IDs of the drafts to be deleted. |

## Sample response (HTTP 200)

```json
{
  "statusMsg": "Draft has been removed successfully",
  "isSuccess": true
}
```
