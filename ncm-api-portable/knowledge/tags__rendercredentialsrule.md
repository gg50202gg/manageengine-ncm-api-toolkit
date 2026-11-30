# Render Credentials Rule — NCM REST API

- Category: Tags
- Endpoint: renderCredentialsRule
- Method: GET
- Path: /api/json/ncmtags/renderCredentialsRule
- Anchor: rendercredentialsrule
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/tags.html#rendercredentialsrule

## Description

Retrieves detailed information for a specific credential rule, including its associated credential profiles and rule criteria.

## Example URL

```
http://localhost:8060/api/json/ncmtags/renderCredentialsRule?apiKey=********&RULEID=101
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| RULEID | long | No | Unique identifier of the credential rule whose details are to be retrieved. You can use the getAllCredentialRules API to obtain the corresponding RULEID. |

## Sample response (HTTP 200)

```json
{
    "IsDeviceGroupSelected": false,
    "UnselectedDGMap": {
        "1": "All Devices Group",
        "2": "CiscoRouter Group",
        "3": "CiscoSwitch Group",
        "4": "Backup Failure Group",
        "5": "CIS Cisco IOS Group",
        "6": "CIS Cisco ASA Group"
    },
    "LoginId": 1,
    "DG_DESCRIPTION": {
        "1": "ncm.default_devicegroup.description",
        "2": "ncm.ciscorouter_group.description",
        "3": "ncm.ciscoswitch_group.description",
        "4": "ncm.bkupfailure_group.description",
        "5": "ncm.devicegroup.cisco.ios.desc",
        "6": "ncm.devicegroup.cisco.asa.desc"
    },
    "DG_INFO": {
        "1": "All Devices Group",
        "2": "CiscoRouter Group",
        "3": "CiscoSwitch Group",
        "4": "Backup Failure Group",
        "5": "CIS Cisco IOS Group",
        "6": "CIS Cisco ASA Group"
    },
    "profiles": [
        {
            "PROFILENAME": "test",
            "PROFILEID": 301
        }
    ],
    "protocols": [
        {
            "COMBINATIONID": 1,
            "DISPLAYNAME": "SSH"
        },
        {
            "COMBINATIONID": 2,
            "DISPLAYNAME": "SSH - SCP"
        },
        {
            "COMBINATIONID": 3,
            "DISPLAYNAME": "SSH - TFTP"
        },
        {
            "COMBINATIONID": 7,
            "DISPLAYNAME": "SSH - SFTP"
        },
        {
            "COMBINATIONID": 4,
            "DISPLAYNAME": "TELNET"
        },
        {
            "COMBINATIONID": 5,
            "DISPLAYNAME": "TELNET - TFTP"
        },
        {
            "COMBINATIONID": 6,
... (67 lines total)
```
