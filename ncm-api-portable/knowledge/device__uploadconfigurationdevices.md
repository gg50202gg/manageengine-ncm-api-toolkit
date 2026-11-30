# Upload Configuration Devices — NCM REST API

- Category: Device
- Endpoint: uploadConfigDevices
- Method: POST
- Path: /api/json/ncmdevice/uploadConfigDevices
- Anchor: uploadconfigurationdevices
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#uploadconfigurationdevices

## Description

This API enables bulk configuration uploads to devices based on their label names, making it easier to efficiently manage and update multiple devices at once.

## Example URL

```
http://localhost:8060/api/json/ncmdevice/uploadConfigDevices?apiKey=********&RESOURCE_ID=[305]&LABEL_NAME="BASELINE"&DOWNLOAD_OPTION="DOWNLOAD_LATER"&SCHEDULE_DATE="10/10/2026"&SCHEDULE_HOUR=10&SCHEDULE_MINUTE=10
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| LABEL_NAME | - | yes | Name of the label - This value can be obtained from the field DOWNLOADLABELDATA in the response of updateConfigDevicesPrerender API. |
| RESOURCE_ID | JSONArray | No | Resource ids of the devices |
| DEVICE_GROUP_ID | long | No | ID of the device group |
| DOWNLOAD_OPTION | - | No | Download Option - The value can be either DOWNLOAD_LATER or DOWNLOAD_NOW, indicates that you want to upload Now or Schedule later with the help of SCHEDULE_DATE, SCHEDULE_HOUR and SCHEDULE_MINUTE params. @Deprecated: DOWNLOAD_LATER option is deprecated. |
| SCHEDULE_DATE | - | No | Schedule Date - The format of the date must be DD/MM/YYYY. |
| SCHEDULE_HOUR | - | No | Schedule Hours in HH (24 Hours Format) |
| SCHEDULE_MINUTE | - | No | Schedule Minutes in MM |

## Sample response (HTTP 200)

```json
{"statusMsg":"Label-based upload Triggered successfully","isSuccess":true}
```
