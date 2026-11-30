# Get Credetial Profile Info — NCM REST API

- Category: Settings
- Endpoint: credentialPreRenders
- Method: GET
- Path: /api/json/ncmsettings/credentialPreRenders
- Anchor: getcredetialprofileinfo
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getcredetialprofileinfo

## Description

Provides the details of specific credential profile. We can fetch the details with either 'Profile Id' or 'Profile Name'

## Example URL

```
http://localhost:8060/api/json/ncmsettings/credentialPreRenders?apiKey=********&PROFILENAME=Cisco_SSH_Profile
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| PROFILEID | long | No | ID of the credential profile |
| PROFILENAME | - | No | Name of the profile |

## Sample response (HTTP 200)

```json
{
  "PROFILENAME": "Cisco SSH",
  "PROFILEDESCRIPTION": "",
  "PROFILEPROPERTIESMAP": {
    "SnmpPort": "161",
    "SSH_LoginName": "userTest",
    "PROFILENAME": "Cisco SSH",
    "TELNET_EnablePassword": "",
    "SSH_EnableUserName": "",
    "TELNET_EnablePrompt": "",
    "TELNET_Prompt": "",
    "TELNET_Password": "",
    "TELNET_EnablePasswordType": "enablePassword",
    "WriteCommunity": "",
    "ReadCommunity": "",
    "SSH_EnablePasswordType": "enablePassword",
    "TELNET_LoginName": "",
    "SnmpVersion": "0",
    "SSH_EnablePrompt": "#",
    "SSH_EnablePassword": "",
    "SSH_Prompt": ">|#",
    "TELNET_EnableUserName": "",
    "SSH_Password": "not_to_display"
  }
}
```
