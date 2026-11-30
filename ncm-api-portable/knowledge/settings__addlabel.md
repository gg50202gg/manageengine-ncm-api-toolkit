# Add Label — NCM REST API

- Category: Settings
- Endpoint: addLabel
- Method: POST
- Path: /api/json/ncmsettings/addLabel
- Anchor: addlabel
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#addlabel

## Description

Adds a new label for configuration management. Labels help categorize or tag configurations for better organization and retrieval.

## Example URL

```
http://localhost:8060/api/json/ncmsettings/addLabel?apiKey=********&LABEL_NAME=Stable%20Configs&DESCRIPTION=Configuration%20proven%20stable%20in%20production
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| LABEL_NAME | - | yes | Name of the label to be created. |
| DESCRIPTION | - | No | Description of the label to define its purpose or usage. |

## Sample response (HTTP 200)

```json
{
  "statusMsg": "Label  Stable Configs has been added successfully",
  "isSuccess": true
}
```
