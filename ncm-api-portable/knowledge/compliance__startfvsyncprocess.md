# Start FV Sync Process — NCM REST API

- Category: Compliance
- Endpoint: startFirmwareVulDataSyncProcess
- Method: POST
- Path: /api/json/ncmcompliance/startFirmwareVulDataSyncProcess
- Anchor: startfvsyncprocess
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#startfvsyncprocess

## Description

Initiates synchronization of firmware vulnerability data with the NCM Data Center.
This API should be used to trigger an immediate sync to update the local vulnerability information with the latest available data from NCM Data Center.

## Example URL

```
http://localhost:8060/api/json/ncmcompliance/startFirmwareVulDataSyncProcess?apiKey=********
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |

## Sample response (HTTP 200)

```json
{"showMsg":true,"isSuccess":true,"status":""}
```
