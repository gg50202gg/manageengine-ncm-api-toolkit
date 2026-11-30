# Edit Server Settings — NCM REST API

- Category: Settings
- Endpoint: updateServerSettings
- Method: POST
- Path: /api/json/ncmsettings/updateServerSettings
- Anchor: editserversettings
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#editserversettings

## Description

Updates the existing server configuration settings including TFTP, SCP, and SYSLOG servers

## Example URL

```
http://localhost:8060/api/json/ncmsettings/updateServerSettings?apiKey=********&TFTP_COMBO_IP=allip&TFTP_BOX_VISIBLE=192.168.1.10&TFTP_BOX_HIDDEN=192.168.1.11&TFTP_OPERATIONS=starttftp&SCP_COMBO_IP=localhost&SCP_BOX_VISIBLE=192.168.1.12&SCP_BOX_HIDDEN=192.168.1.13&SCP_OPERATIONS=startscp&SYSLOG_COMBO_IP=192.168.1.14&SYSLOG_BOX_VISIBLE=192.168.1.15&SYSLOG_BOX_HIDDEN=192.168.1.16&SYSLOG_OPERATIONS=startsyslog&SYSLOG_PORT=514,515&THREAD_COUNT=10
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| TFTP_COMBO_IP | - | yes | IP address for TFTP operations (supports allip, localhost, or specific IP). |
| TFTP_BOX_VISIBLE | - | yes | IP address of the visible TFTP interface. |
| TFTP_BOX_HIDDEN | - | yes | IP address of the hidden TFTP interface. |
| TFTP_OPERATIONS | - | yes | Specifies the operation to perform on the TFTP server. Valid values are: * starttftp — to start the TFTP server * stoptftp — to stop the TFTP server |
| SCP_COMBO_IP | - | yes | IP address for SCP operations (supports allip, localhost, or specific IP). |
| SCP_BOX_VISIBLE | - | yes | IP address of the visible SCP interface. |
| SCP_BOX_HIDDEN | - | yes | IP address of the hidden SCP interface. |
| SCP_OPERATIONS | - | yes | Specifies the operation to perform on the SCP server. Valid values are: * startscp — to start the SCP server * stopscp — to stop the SCP server |
| SYSLOG_COMBO_IP | - | yes | IP address for SYSLOG operations (supports allip, localhost, or specific IP). |
| SYSLOG_BOX_VISIBLE | - | yes | IP address of the visible SYSLOG interface. |
| SYSLOG_BOX_HIDDEN | - | yes | IP address of the hidden SYSLOG interface. |
| SYSLOG_OPERATIONS | - | yes | Specifies the operation to perform on the Syslog server. Valid values are: * startsyslog — to start the Syslog server * stopsyslog — to stop the Syslog server |
| SYSLOG_PORT | - | yes | Port(s) to be used for SYSLOG communication. Supports comma-separated values. |
| THREAD_COUNT | int | yes | Number of threads to be used for ncm server operations. |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
  "statusMsg": "Configuration changes updated successfully.",
  "isSuccess": true
}
```
