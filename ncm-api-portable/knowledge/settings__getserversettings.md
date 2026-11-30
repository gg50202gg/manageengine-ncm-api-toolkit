# Get Server Settings — NCM REST API

- Category: Settings
- Endpoint: serverSettings
- Method: GET
- Path: /api/json/ncmsettings/serverSettings
- Anchor: getserversettings
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getserversettings

## Description

Fetches pre-rendered details of current server settings such as TFTP, SCP, and SYSLOG configurations

## Example URL

```
http://localhost:8060/api/json/ncmsettings/serverSettings?apiKey=********
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
  "THREAD_COUNT": "20",
  "syslogServerDetail": "allip",
  "SCP_ADDRESS": "172.24.138.26",
  "SYSLOG_SERVER_STATUS": "startsyslog",
  "TFTP_ADDRESS": "172.24.138.26",
  "SCP_SERVER_STATUS": "startscp",
  "TFTP_SERVER_STATUS": "starttftp",
  "SYSLOG_PORT": [
    "519",
    "514"
  ],
  "SYSLOG_ADDRESS": "172.24.138.26",
  "SCP_RUNNING": true,
  "scpServerDetail": "allip",
  "SYSLOG_RUNNING": true,
  "isScpPwdChanged": true,
  "tftpServerDetail": "allip",
  "TFTP_RUNNING": true,
  "LOCALHOST": "localhost (172.24.138.26)",
  "SERVER_ADDR": [
    "192.168.217.1",
    "192.168.114.1"
  ]
}
```
