# Get Associated Credential — NCM REST API

- Category: Settings
- Endpoint: getCredentials
- Method: POST
- Path: /api/json/ncmsettings/getCredentials
- Anchor: getassociatedcredential
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#getassociatedcredential

## Description

Provides the details on credentials that are applied manually to the devices and if credentials were applied via profile check "/ncmsettings/credentialPreRenders" api

## Example URL

```
http://localhost:8060/api/json/ncmsettings/getCredentials?apiKey=********&resourceIds=[101,102,103]
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| resourceIds | JSONArray | yes | Unique identifier of the device. |

## Sample response (HTTP 200)

```json
{
  "telnet_enableUserNamePrompt": ":",
  "snmp_writeCommunity": "",
  "snmp_contextName": "",
  "profile_telnet_loginName": true,
  "profile_snmp_userName": true,
  "profile_ssh_enablePasswordType": true,
  "ssh_loginPrompt": ":",
  "sshProfileName": "",
  "DOMINANT_PERS": "FortiGateFirewallVersion6",
  "telnet_enableUserName": "",
  "profile_telnet_enableUserName": true,
  "telnet_enableUserName_loaded_from_pam": false,
  "RESOURCEID_LIST": [
    2
  ],
  "telnet_port": "23",
  "ssh_enableUserName": "",
  "ssh_enablePasswordPrompt": ":",
  "ProtocolList": [
    "SSH",
    "SSH - TFTP",
    "TELNET",
    "TELNET - TFTP",
    "REST API"
  ],
  "SelectedProtocolList": "SSH",
  "profile_telnet_password": true,
  "snmp_authPassword": "",
  "profile_snmp_privProtocol": true,
  "ssh_enablePrompt": "",
  "profileDisplayList": [
    "Cisco140",
    "dsa",
    "Snmp_Public",
    "Snmp_Test",
    "Test"
  ],
  "snmp_version": "",
  "profile_telnet_enablePasswordType": true,
  "profile_ssh_enableUserName": true,
  "snmp_authProtocol": "",
  "profile_snmp_privPassword": true,
  "telnet_enablePasswordType": "",
  "ssh_loginName_loaded_from_pam": false,
  "profile_ssh_enablePassword": true,
  "ssh_enableUserName_loaded_from_pam": false,
  "telnet_loginName_loaded_from_pam": false,
  "ssh_port": "22",
  "profile_telnet_prompt": true,
  "telnet_enablePassword": "",
  "authMode": "password",
  "telnet_prompt": "",
  "telnet_loginName": "",
  "profile_snmp_writeCommunity": true,
  "ssh_passwordPrompt": ":",
  "profile_ssh_password": true,
  "telnet_enablePrompt": "",
  "sshKeyList": [
    "DSA Profile"
... (98 lines total)
```
