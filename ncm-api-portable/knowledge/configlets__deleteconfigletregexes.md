# Delete Configlet Regexes — NCM REST API

- Category: Configlets
- Endpoint: deleteNCMRegex
- Method: POST
- Path: /api/json/ncmconfiglets/deleteNCMRegex
- Anchor: deleteconfigletregexes
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/configlets.html#deleteconfigletregexes

## Description

Deletes one or more regex entries

## Example URL

```
http://localhost:8060/api/json/ncmconfiglets/deleteNCMRegex?apiKey=********&regexIds=[301,302,303]
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| regexIds | JSONArray | yes | List of regex IDs to be deleted |

## Sample response (HTTP 200)

```json
{
  "statusMsg": "Regexes are successfully deleted",
  "isSuccess": true
}
```
