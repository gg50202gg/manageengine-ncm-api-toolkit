# Add New Draft — NCM REST API

- Category: Config
- Endpoint: exeNewDraft
- Method: POST
- Path: /api/json/ncmconfig/exeNewDraft
- Anchor: addnewdraft
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/config.html#addnewdraft

## Description

Adds a new configuration draft or updates an existing one for a specific device. Drafts allow users to make, review, and test configuration changes before applying them to the live device configuration, helping maintain controlled network updates.

## Example URL

```
http://localhost:8060/api/json/ncmconfig/exeNewDraft?apiKey=********&ANNOTATION=Update%20NTP%20configuration%20for%20device%20security&FILE_CONTENTS=ntp%20server%2010.20.30.40%20prefer&DRAFT_NAME=NTPUpdateDraft&RESOURCEID=305
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| DRAFT_ID | long | No | Unique identifier of the draft. Required when updating an existing draft. |
| ANNOTATION | - | yes | Description or remarks explaining the purpose or details of the draft configuration. |
| FILE_CONTENTS | String | yes | The actual configuration content or commands included in the draft. |
| DRAFT_NAME | - | No | Name assigned to the draft. |
| RESOURCEID | long | No | Resource ID of the device for which the draft configuration is being created or updated. |
| VERSION_ID | long | No | ID of the specific configuration version on which the draft is based. |

## Sample response (HTTP 200)

```json
{
  "DRAFT_ID": "302",
  "statusMsg": "Draft Running Version 8 Draft updated successfully",
  "isSuccess": true
}
```
