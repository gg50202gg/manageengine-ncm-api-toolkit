# Test Credentials — NCM REST API

- Category: Settings
- Endpoint: saveandTestResult
- Method: GET
- Path: /api/json/ncmsettings/saveandTestResult
- Anchor: testcredentials
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#testcredentials

## Description

Saves the Credential and Validates. Once connection with network device is established we execute configuration backup for either startup or running to verify execution

## Example URL

```
http://localhost:8060/api/json/ncmsettings/saveandTestResult?apiKey=********&RESOURCEID=101&BACKUP_STATUS=true
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| RESOURCEID | long | yes | Resource id - Unique Id of the device for which we need to validate credentials |
| BACKUP_STATUS | boolean | No | If set as 'true', backup will be triggered automatically if validation is successfull |

## Sample response (HTTP 200)

```json
{
  "CREDENTIAL_VALUES": {
    "Login Prompt": ":",
    "Password Prompt": ":",
    "Enable Password": "",
    "Port": "22",
    "Enable Prompt": "",
    "Enable Password Prompt": ":",
    "Prompt": ">|#",
    "Login Name": "sriv",
    "Password": "**********"
  },

  "RESPONSE_MAP": {
    "2": "nCiscoRouter140#",
    "4": "nUsing 55403 out of 262136 bytes, uncompressed size=277529 bytesnUncompressed configuration from 55403 bytes to 277529 bytesn!n! Last configuration change at 10:14:10 UTC Mon Nov 3 2025 by srivn!nversion 15.4nno service padnservice tcp-keepalives-innservice timestamps debug datetime localtime show-timezonen...ntransport input nonen!nscheduler allocate 20000 1000n!nendnnCiscoRouter140#"
  },

  "EXECUTION_STATUS": true,
  "BACKUP_OPERATION_AVAILABLE": true,
  "CREDENTIAL_UPDATED": true,
  "PING_AVAILABILITY": true,
  "TESTING_SUPPORTED": true,
  "PROTOCOL_USED": "SSH",
  "EXECUTION_RESULT": false,
  "RESOURCENAME": "10.5.X.X",
  "OPERATION_STATUS": true,

  "exeResultMap": {
    "USERINPUT_MAP": {
      "{UserInput:scp_password}": "SCPDeviceExpert",
      "{UserInput:ABSOLUTE_FILE_NAME}": "/home/test/hari/NCM_ESS_RESTAPIDOCUMENTATION/OpManager/tftp_files/305_ConfigFile.txt",
      "{UserInput:fileFormat}": "Text",
      "{UserInput:syslog_server_detail}": "allip",
      "{UserInput:scp_server_status}": "startscp",
      "{UserInput:EnablePrompt}": ">|#",
      "{UserInput:RndNo}": "758827516",
      "{UserInput:LogLevel}": "INFO",
      "{UserInput:file_name}": "305_ConfigFile.txt",
      "{UserInput:scp_username}": "deviceexpert",
      "{UserInput:syslog_server_status}": "startsyslog",
      "{UserInput:PMP_ServerPort}": "80",
      "{UserInput:tftp_server_address}": "10.5.X.X",
      "{UserInput:PMP_ServerName}": "",
      "{UserInput:tftp_server_detail}": "allip",
      "{UserInput:EnablePasswordPrompt}": ":",
      "{UserInput:PMP_AuthToken}": "",
      "{UserInput:scp_server_address}": "10.5.X.X",
      "{UserInput:PMP_EnableSync}": "off",
      "{UserInput:syslog_server_address}": "10.5.X.X",
      "{UserInput:Prompt}": ">|#",
      "{UserInput:ftp_server_address}": "10.5.X.X",
      "{UserInput:UploadAudit}": "true",
      "{UserInput:scp_server_detail}": "allip",
      "{UserInput:tftp_server_status}": "starttftp",
      "{UserInput:EnablePassword}": ""
    },

    "TASK_HANDLING": true,
    "IS_ITERATIVE": false,
... (91 lines total)
```
