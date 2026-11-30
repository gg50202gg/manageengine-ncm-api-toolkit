# Edit Credential Profile — NCM REST API

- Category: Settings
- Endpoint: updateSharedProfile
- Method: POST
- Path: /api/json/ncmsettings/updateSharedProfile
- Anchor: editcredentialprofile
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#editcredentialprofile

## Description

Update the particular credential profile

## Example URL

```
http://localhost:8060/api/json/ncmsettings/updateSharedProfile?apiKey=********&PROFILEID=101&IS_SNMP_PROFILE=true&PROFILENAME=Cisco_SNMP_Profile&snmp_port=161&snmp_version=3&snmp_username=admin&snmp_contextname=default&snmp_authprotocol=22&snmp_privprotocol=49&snmp_authpassword=password123&snmp_privpassword=secret456&snmp_readcommunity=public&snmp_writecommunity=writeonly&PROFILEDESCRIPTION=Updated%20SNMP%20Profile%20for%20Cisco
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| PROFILEID | long | yes | ID of the credential profile |
| IS_SNMP_PROFILE | boolean | No | Set of 'true' if it is an SNMP profile |
| PROFILENAME | - | No | Name of the profile |
| snmp_port | int | No | Port over which we need to communicate with SNMP |
| snmp_version | int | No | SNMP Version - Provide value as 3 for SNMP V3,1 for SNMP V1&V2C |
| snmp_username | String | No | Username to enable secure communication with device. Mandatory if going to associate SNMP V3 Profile |
| snmp_contextname | String | No | Name of the context which you want to read or write using SNMP |
| snmp_authprotocol | - | No | Authentication algorithm used to verify identity (20=None, 21=MD5 and 22=SHA) |
| snmp_privprotocol | - | No | Encryption alogorithm to be used on SNMP data (49=AES 128, 50=DES and 51=None) |
| snmp_authpassword | String | No | Password used with Auth Protocol to authenticate snmp user |
| snmp_privpassword | String | No | Password used for encryption. Mandatory if SNMP Priv Protocol is provided with a value |
| snmp_readcommunity | String | No | Similar to password. Provides only read access using SNMP |
| snmp_writecommunity | String | No | Similar to password. Provides read-write access using SNMP |
| telnet_loginname | String | No | Username of the network device for Telnet Connection |
| telnet_password | String | No | Password of the network device for Telnet Connection |
| telnet_prompt | String | No | Prompt received from network device after successfull authentication (eg: if hostname# is received then prompt is #) |
| telnet_enableUserName | String | No | Username of privilege command(eg: enable,clish,etc) if applicable for the network device |
| telnet_enablepassword | String | No | Password of privilege command(eg: enable,clish,etc) if applicable for the network device |
| telnet_enablepasswordType | - | No | Type of Enable Password the device expects. There are 3 types 1. enablePassword - Usual format where once enable command is entered devices asks for enable username and password 2. noEnablePassword - We directly enter into privilege mode once enable command is entered. Device won't prompt for any credentials 3. emptyEnablePassword - Once enable command is send device prompts for password. But password need not be provided. You get privilege access just with an enter |
| telnet_enableprompt | String | No | Prompt received from network device after successfull authentication of privilege command |
| ssh_loginname | String | No | Username of the network device for SSH Connection |
| ssh_password | String | No | Password of the network device for SSH Connection |
| ssh_prompt | String | No | Prompt received from network device after successfull authentication (eg: if hostname# is received then prompt is #) |
| ssh_enableUserName | String | No | Username of privilege command(eg: enable,clish,etc) if applicable for the network device |
| ssh_enablepassword | String | No | Password of privilege command(eg: enable,clish,etc) if applicable for the network device |
| ssh_enablepasswordType | - | No | Type of Enable Password the device expects. There are 3 types 1. enablePassword - Usual format where once enable command is entered devices asks for enable username and password 2. noEnablePassword - We directly enter into privilege mode once enable command is entered. Device won't prompt for any credentials 3. emptyEnablePassword - Once enable command is send device prompts for password. But password need not be provided. You get privilege access just with an enter |
| ssh_enableprompt | String | No | Prompt received from network device after successfull authentication of privilege command |
| PROFILEDESCRIPTION | - | No | Description of the credential profile |

## Sample response (HTTP 200)

```json
{
  "statusMsg": "Credential profile Cisco140 has been updated and the credential update process for the associated devices has been initiated successfully",
  "isSuccess": true
}
```
