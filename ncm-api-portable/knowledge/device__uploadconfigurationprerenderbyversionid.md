# Upload Configuration Prerender By VersionID — NCM REST API

- Category: Device
- Endpoint: uploadConfigPreRenders
- Method: GET
- Path: /api/json/ncmdevice/uploadConfigPreRenders
- Anchor: uploadconfigurationprerenderbyversionid
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#uploadconfigurationprerenderbyversionid

## Description

This API provides preliminary information for a specified VERSION_ID. The response includes whether upload approval is required, the configuration file ID (to be supplied to the exeUploadConfig API), any unsupported operations, the configuration file type like Running/Startup, the type of upload like Version based and the current status indicating whether the upload is allowed.

## Example URL

```
http://localhost:8060/api/json/ncmdevice/uploadConfigPreRenders?apiKey= ********&VERSION_ID=301
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| VERSION_ID | long | No | Version Id - This value can be obtained from getDevChanges API. |
| DOWNLOAD_TYPE | - | No | Download Type - VERSION_BASED or DRAFT_BASED |
| DOWNLOAD_AS | - | No | Download As - Type of the configuration Startup or Running |
| COMMENT | - | No | Comment - A text filed that can be used to describe about the config upload operation. |
| DOWNLOAD_OPTION | - | No | Download Option - The value can be either DOWNLOAD_LATER or DOWNLOAD_NOW, indicates that you want to upload Now or Schedule later with the help of SCHEDULE_DATE, SCHEDULE_HOUR and SCHEDULE_MINUTE params. Note: It is not mandatory to specify if the request is for DOWNLOAD_NOW. |
| SCHEDULE_DATE | - | No | Schedule Date - The format of the date must be DD/MM/YYYY. |
| SCHEDULE_HOUR | - | No | Schedule Hours in HH (24 Hours Format) |
| SCHEDULE_MINUTE | - | No | Schedule Minutes in MM |
| SCHEDULE_TYPE | - | No | Schedule Type - The value can be either "Now" or "Only Once", which is similar to Download Option. It is required to specify "Now" for DOWNLOAD_NOW and "Only Once" for DOWNLOAD_LATER". |

## Sample response (HTTP 200)

```json
{
  "DOWNLOAD_NEEDS_APPROVAL": false,
  "DOWNLOAD_TYPE": "VERSION_BASED",
  "NOT_SUPPORTED_DOWNLOAD_OPERATIONS": [],
  "DOWNLOAD_AS": "Running",
  "CONFIG_ID": "621",
  "IS_DOWNLOAD_ALLOWED": true
}
```
