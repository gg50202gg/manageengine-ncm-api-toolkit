# Upload Configuration Prerender By DraftID — NCM REST API

- Category: Device
- Endpoint: uploadConfigPreRenders
- Method: GET
- Path: /api/json/ncmdevice/uploadConfigPreRenders
- Anchor: uploadconfigurationprerenderbydraftid
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#uploadconfigurationprerenderbydraftid

## Description

This API provides preliminary information for a specified DRAFT_ID. The response includes whether upload approval is required, the configuration file ID (to be supplied to the exeUploadConfig API), any unsupported operations, the configuration file type like Running/Startup, the type of upload like Draft based and the current status indicating whether the upload is allowed.

## Example URL

```
http://localhost:8060/api/json/ncmdevice/uploadConfigPreRenders?apiKey=********&DRAFT_ID=101
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| DRAFT_ID | long | No | Draft Id - This value can be obtained from getDevDrafts API. |

## Sample response (HTTP 200)

```json
{
  "DOWNLOAD_NEEDS_APPROVAL": false,
  "DOWNLOAD_TYPE": "DRAFT_BASED",
  "NOT_SUPPORTED_DOWNLOAD_OPERATIONS": [],
  "DOWNLOAD_AS": "Running",
  "CONFIG_ID": "302",
  "IS_DOWNLOAD_ALLOWED": true
}
```
