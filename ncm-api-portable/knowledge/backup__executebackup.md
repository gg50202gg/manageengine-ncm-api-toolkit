# Execute Backup — NCM REST API

- Category: Backup
- Endpoint: exeBackup
- Method: POST
- Path: /api/json/ncmbackup/exeBackup
- Anchor: executebackup
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/backup.html#executebackup

## Description

This API triggers a configuration backup operation immediately. It can be used to back up a single device, multiple devices, or all devices within a specified device group.

## Example URL

```
http://localhost:8060/api/json/ncmbackup/exeBackup?apiKey=********&DEVICE_IDS=[101,102,103,104,105]
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| DEVICE_IDS | JSONArray | No | Resource ids of the devices. |
| IPADDRESS | JSONArray | No | IPAddress |
| DEVICE_GROUP_ID | long | No | ID of the device group |

## Sample response (HTTP 200)

```json
{
    "statusMsg": "Configuration Backup Triggered Successfully.",
    "status": "SUCCESS",
    "isSuccess": true
}
```
