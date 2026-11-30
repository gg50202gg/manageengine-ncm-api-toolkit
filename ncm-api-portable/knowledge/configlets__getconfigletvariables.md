# Get Configlet Variables — NCM REST API

- Category: Configlets
- Endpoint: getConfigletVariables
- Method: POST
- Path: /api/json/ncmconfiglets/getConfigletVariables
- Anchor: getconfigletvariables
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/configlets.html#getconfigletvariables

## Description

Retrieves variable/parameter definitions from a configlet template.

## Example URL

```
http://localhost:8060/api/json/ncmconfiglets/getConfigletVariables?apiKey=********&template_content=copy%20${SOURCE_FILE_NAME}%20${DESTINATION_FILE_NAME}&isEdit=true
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| template_content | String | No | Content of the configlet which has to be applied over the device |
| isEdit | boolean | No | Indicates whether it’s in edit mode.or a yet-create configlet |
| template_id | long | No | Id of the programmable configlet |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
  "types": [
    {
      "name": "Dropdown",
      "id": "LIST"
    },
    {
      "name": "Multi-Select",
      "id": "MULTISELECT"
    },
    {
      "name": "Password",
      "id": "PASSWORD"
    },
    {
      "name": "Option",
      "id": "OPTIONS"
    },
    {
      "name": "Boolean",
      "id": "BOOLEAN"
    },
    {
      "name": "Text",
      "id": "TEXT"
    }
  ],
  "custom_variables": [
    {
      "default_values": "",
      "displayname": "Range",
      "name": "range",
      "description": "Slots to be upgraded in the stack",
      "type": "TEXT",
      "userdefined": true,
      "mapped_regex": {
        "name": "Positive Integer",
        "id": 3,
        "value": "^[1-9]d*$"
      },
      "isHidden": false
    },
    {
      "default_values": "",
      "displayname": "Source file name",
      "name": "SOURCE_FILE_NAME",
      "description": "Source firmware file to be upgraded.",
      "type": "TEXT",
      "userdefined": true,
      "mapped_regex": {
        "id": 0
      },
      "isHidden": false
    },
    {
      "default_values": "",
      "displayname": "Destination file name",
      "name": "DESTINATION_FILE_NAME",
      "description": "Destination firmware file in the device.",
      "type": "TEXT",
... (87 lines total)
```
