# Delete Configlet Group — NCM REST API

- Category: Configlets
- Endpoint: deleteConfigletGroup
- Method: POST
- Path: /api/json/ncmconfiglets/deleteConfigletGroup
- Anchor: deleteconfigletgroup
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/configlets.html#deleteconfigletgroup

## Description

Deletes the specified configlet group

## Example URL

```
http://localhost:8060/api/json/ncmconfiglets/deleteConfigletGroup?apiKey=********&group_id=101
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| group_id | long | yes | ID of configlet group that needs to be deleted |

## Sample response (HTTP 200)

```json
{
  "statusMsg": "Configlet group is deleted successfully.",
  "isSuccess": true
}
```
