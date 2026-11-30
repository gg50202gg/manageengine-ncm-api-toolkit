# Authorize Unauthorize a Configuration Version — NCM REST API

- Category: Config
- Endpoint: exeAuthorize
- Method: POST
- Path: /api/json/ncmconfig/exeAuthorize
- Anchor: authorizeunauthorizeaconfigurationversion
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/config.html#authorizeunauthorizeaconfigurationversion

## Description

Authorizes or unauthorizes a specific configuration version for a device. This API helps validate changes by marking a configuration as approved (authorized) or rejected (unauthorized), supporting controlled network configuration management.

## Example URL

```
http://localhost:8060/api/json/ncmconfig/exeAuthorize?apiKey=********&VERSION_ID=[616]&AUTHORIZE_CHANGES=false&MESSAGE_BOX=Unauthorized%20change%20detected
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| VERSION_ID | JSONArray | No | List of configuration version IDs to be authorized or unauthorized. |
| AUTHORIZE_CHANGES | boolean | No | Specify whether to authorize (true) or unauthorize (false) the changes. |
| MESSAGE_BOX | String | No | Message or note to include while authorizing or unauthorizing the configuration |

## Sample response (HTTP 200)

```json
{
  "noLabel": true,
  "ConfigSize": "809.00 Bytes",
  "ChangedBy": "Not Available",
  "BackedupBy": "admin",
  "CapturedOn": "Nov 06, 2025 11:45 AM",
  "VersionNo": 11,
  "LabelName": "No labels associated with this version",
  "Vlan": 623,
  "FileFormat": "Text",
  "Annotation": "Configuration stored as a result of manual backup operation.",
  "BASE_LINE_VERSION": 622,
  "versionId": 616,
  "statusMsg": "Authorized",
  "FileType": "Vlan",
  "ChangeType": 0,
  "Content": "nnVirtual LAN ID:  1 (IEEE 802.1Q Encapsulation)nn   vLAN Trunk Interface:   GigabitEthernet0/1nn   Protocols Configured:<configuraion content> Transmitted:nnGigabitEthernet0/1.1 (10)nn   0 packets, 0 bytes inputn   0 packets, 0 bytes outputn",
  "Running": 621,
  "Startup": 613,
  "HostName": "10.5.x.x",
  "isSuccess": true,
  "fileId": 603
}</configuraion>
```
