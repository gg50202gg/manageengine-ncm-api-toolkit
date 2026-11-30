# Set a Config Version as Baseline — NCM REST API

- Category: Config
- Endpoint: exeSetasBaseLine
- Method: POST
- Path: /api/json/ncmconfig/exeSetasBaseLine
- Anchor: setaconfigversionasbaseline
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/config.html#setaconfigversionasbaseline

## Description

Marks a specific configuration version as the baseline version for a device. Baseline versions serve as reference points for future comparisons, helping track changes and maintain network consistency.

## Example URL

```
http://localhost:8060/api/json/ncmconfig/exeSetasBaseLine?apiKey=********&VERSION_ID=616&SET_AS_BASELINE=true
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| VERSION_ID | long | yes | ID of the configuration version to set as baseline. |
| SET_AS_BASELINE | boolean | No | Specify whether this version should be set as baseline. It should be provided as 'true' mandatorily |

## Sample response (HTTP 200)

```json
{
  "ConfigSize": "809.00 Bytes",
  "ChangedBy": "Not Available",
  "BackedupBy": "admin",
  "CapturedOn": "Nov 06, 2025 11:45 AM",
  "VersionNo": 11,
  "LabelName": "BASELINE",
  "Vlan": 623,
  "FileFormat": "Text",
  "Annotation": "Configuration stored as a result of manual backup operation.",
  "BASE_LINE_VERSION": 616,
  "versionId": 616,
  "statusMsg": "BASELINE label has been associated successfully with the selected version no: 11",
  "FileType": "Vlan",
  "ChangeType": 0,
  "Content": "nnVirtual LAN ID:  1 (IEEE 802.1Q Encapsulation)nn   vLAN Trunk Interface:   GigabitEthernet0/1nn   Protocols Configured:<configuraion content> Transmitted:nnGigabitEthernet0/1.1 (10)nn   0 packets, 0 bytes inputn   0 packets, 0 bytes outputn",
  "Running": 621,
  "Startup": 613,
  "HostName": "10.5.x.x",
  "isSuccess": true,
  "fileId": 603,
  "BaseLine": 1
}</configuraion>
```
