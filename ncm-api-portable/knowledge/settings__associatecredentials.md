# Associate Credentials — NCM REST API

- Category: Settings
- Endpoint: assocCredential
- Method: POST
- Path: /api/json/ncmsettings/assocCredential
- Anchor: associatecredentials
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#associatecredentials

## Description

Associates the network devices with their respective credentials. We use two modes of authentication.
1. SSH Key-Based Authentication
2. Password Based Authentication
You can also associate profiles created instead of providing complete credentials directly.
Password Based Authentication works with both SSH & Telnet connections.
In addition SNMP Connections and Rest API based connections are also supported. You can associate SNMP Profiles to enable SNMP communication with the network device or provide Rest API credentials to perform api based operations.

## Example URL

```
http://localhost:8060/api/json/ncmsettings/assocCredential?apiKey=aa969becbd20e6bd8a2d4cca602aab42&protocolCombinationList=SSH&SSH_LOGINNAME=ncm&SSH_PASSWORD=use7*r&SSH_PROMPT=>&SSH_ENABLEPASSWORD=pass@w0rd&SSH_ENABLEPROMPT=%23&authMode=password&BACKUP_STATUS=true&RESOURCEID_LIST=6008
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| authMode | - | No | Type of authentication to access the device . It can be either "SSH Key-Based" or "Password Based" |
| SSH_PRIVATEKEYID | - | No | SSH Key Name of SSH Key Profile |
| UPDATE_TYPE | - | No | @Depcricated : Ignore this param |
| BACKUP_STATUS | boolean | No | Set as 'true', if wants to trigger Backup operation automatically once credential is applied |
| TEST_CRED | boolean | No | Set as 'true', if wants to test the provided credential's validity before triggering backup |
| RESOURCEID_LIST | - | yes | List of Resource Ids - List of device's unique id for which the credential needs to be applied |
| SNMP_PROFILELIST | - | No | SNMP Profile Name that needs to be associated with device. If profile name is provided ignore other credential parameters |
| SNMP_VERSION | - | No | SNMP Version - Provide value as 3 for SNMP V3,1 for SNMP V1&V2C |
| SNMP_PORT | - | No | Port over which we need to communicate with SNMP |
| SNMP_READCOMMUNITY | String | No | Similar to password. Provides only read access using SNMP |
| SNMP_WRITECOMMUNITY | String | No | Similar to password. Provides read-write access using SNMP |
| SNMP_USERNAME | String | No | Username to enable secure communication with device. Mandatory if going to associate SNMP V3 Profile |
| SNMP_CONTEXTNAME | String | No | Name of the context which you want to read or write using SNMP |
| SNMP_AUTHPROTOCOL | - | No | Authentication algorithm used to verify identity (20=None, 21=MD5 and 22=SHA) |
| SNMP_AUTHPASSWORD | String | No | Password used with Auth Protocol to authenticate snmp user |
| SNMP_PRIVPROTOCOL | - | No | Encryption alogorithm to be used on SNMP data (49=AES 128, 50=DES and 51=None) |
| SNMP_PRIVPASSWORD | String | No | Password used for encryption. Mandatory if SNMP Priv Protocol is provided with a value |
| SNMP_NATIP | - | No | @Depcricated : Ignore this param |
| TELNET_PROFILELIST | - | No | Telnet Profile Name that needs to be associated with device. If profile name is provided ignore other credential parameters |
| TELNET_LOGINNAME | String | No | Username of the network device for Telnet Connection |
| TELNET_PASSWORD | String | No | Password of the network device for Telnet Connection |
| TELNET_PROMPT | String | No | Prompt received from network device after successfull authentication (eg: if hostname# is received then prompt is #) |
| TELNET_ENABLEUSERNAME | String | No | Username of privilege command(eg: enable,clish,etc) if applicable for the network device |
| TELNET_ENABLEPASSWORD | String | No | Password of privilege command(eg: enable,clish,etc) if applicable for the network device |
| TELNET_ENABLEPROMPT | String | No | Prompt received from network device after successfull authentication of privilege command |
| TELNET_NATIP | - | No | @Depcricated : Ignore this param |
| TELNET_PORT | - | No | Port to which we need to establish Telnet Connection |
| TELNET_LOGINPROMPT | String | No | Provide what the device prompts when it requests for username (eg : login: or :) |
| TELNET_PASSWORDPROMPT | String | No | Provide what the device prompts when it requests for password(eg : password: or :) |
| TELNET_ENABLEUSERNAMEPROMPT | String | No | Provide what the device prompts when it requests for "Enable Username" (eg : username: or :) |
| TELNET_ENABLEPASSWORDPROMPT | String | No | Provide what the device prompts when it requests for "Enable Password" (eg : password: or :) |
| TELNET_ENABLEPASSWORDTYPE | - | No | Type of Enable Password the device expects. There are 3 types 1. enablePassword - Usual format where once enable command is entered devices asks for enable username and password 2. noEnablePassword - We directly enter into privilege mode once enable command is entered. Device won't prompt for any credentials 3. emptyEnablePassword - Once enable command is send device prompts for password. But password need not be provided. You get privilege access just with an enter |
| SSH_PROFILELIST | - | No | SSH Profile Name that needs to be associated with device. If profile name is provided ignore other credential parameters |
| SSH_LOGINNAME | String | No | Username of the network device for SSH Connection |
| SSH_PASSWORD | String | No | Password of the network device for SSH Connection |
| SSH_PROMPT | String | No | Prompt received from network device after successfull authentication (eg: if hostname# is received then prompt is #) |
| SSH_ENABLEUSERNAME | String | No | Username of privilege command(eg: enable,clish,etc) if applicable for the network device |
| SSH_ENABLEPASSWORD | String | No | Password of privilege command(eg: enable,clish,etc) if applicable for the network device |
| SSH_ENABLEPROMPT | String | No | Prompt received from network device after successfull authentication of privilege command |
| SSH_NATIP | - | No | @Depcricated : Ignore this param |
| SSH_PORT | - | No | Port to which we need to establish SSH Connection |
| SSH_LOGINPROMPT | String | No | Provide what the device prompts when it requests for username (eg : login: or :) |
| SSH_PASSWORDPROMPT | String | No | Provide what the device prompts when it requests for password(eg : password: or :) |
| SSH_ENABLEUSERNAMEPROMPT | String | No | Provide what the device prompts when it requests for "Enable Username" (eg : username: or :) |
| SSH_ENABLEPASSWORDPROMPT | String | No | Provide what the device prompts when it requests for "Enable Password" (eg : password: or :) |
| SSH_ENABLEPASSWORDTYPE | - | No | Type of Enable Password the device expects. There are 3 types 1. enablePassword - Usual format where once enable command is entered devices asks for enable username and password 2. noEnablePassword - We directly enter into privilege mode once enable command is entered. Device won't prompt for any credentials 3. emptyEnablePassword - Once enable command is send device prompts for password. But password need not be provided. You get privilege access just with an enter |
| protocolCombinationList | - | No | Connection Type - SSH or Telnet or SNMP or Rest API. Value can also be the combination with transfer protocols like Telnet-Tftp or SSH - SCP or SSH - Sftp or SNMP - Tfrp |
| REST_API_PARAMS | JSONArray | No | This is an optional JSONArray to save the REST Credentials of the device into DB. It is a JSONArray of Objects where each object contains three keys as follows: name: String value: String isPassword: boolean |

## Sample response (HTTP 200)

```json
{
    "statusMsg": "Credential values have been updated successfully",
    "isSuccess": true
}
```
