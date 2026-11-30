# Add Programmable Configlet — NCM REST API

- Category: Configlets
- Endpoint: addProConfiglets
- Method: POST
- Path: /api/json/ncmconfiglets/addProConfiglets
- Anchor: addprogrammableconfiglet
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/configlets.html#addprogrammableconfiglet

## Description

Add a new programmable configlet for automation or device configuration. Allows defining commands, variables, define multiple conditions , loop over data fetched from device, and data-driven scripts for advanced programmatic configuration management.

## Example URL

```
http://localhost:8060/api/json/ncmconfiglets/addProConfiglets?apiKey=********&configlet_name="Show%20Version"&description="show%20command%20execution"&vendor="Cisco"&device_execution_mode="Multiple_Device"&BACKUP_BEFORE_TEMPLATE=true&BACKUP_AFTER_TEMPLATE=true&variables=[]&configlet_content="$device.execute("show version")"
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| variables | JSONArray | yes | List of variables available on the configlet. Each variable is represented as a JSON object within an array, defining how input values are collected when the configlet is executed. [ { "name": "", "displayname": "", "description": "", "type": "", "default_value": "", "is_hidden": "", "variable_type": "USERDEFINED" } ] |
| configlet_content | String | yes | Configuration content or script. |
| configlet_name | - | yes | Name of the configlet. |
| description | - | No | Comment on purpose , scope and usage of the configlet |
| BACKUP_BEFORE_TEMPLATE | boolean | No | Specifies whether to backup the configuration before applying the template |
| BACKUP_AFTER_TEMPLATE | boolean | No | Specifies whether to backup the configuration after applying the template |
| vendor | - | No | Vendor name with which the configlet should be associated |
| device_execution_mode | - | No | Mode for configlet execution on the device. 1. Multiple_Device - Configlet can be executed on multiple devices with same input parameters 2. Single_Device - Configlets can be executed only on 1 device at a time |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
    "statusMsg": "Programmable configlet Upgrade Cisco Switches is added successfully.",
    "isSuccess": true
  }
```
