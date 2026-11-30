# Add Device — NCM REST API

- Category: Settings
- Endpoint: addDevice
- Method: POST
- Path: /api/json/ncmsettings/addDevice
- Anchor: adddevice
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/settings.html#adddevice

## Description

This API is used to add non-snmp devices which cannot be or not discovered automatically to the NCM manually.
We can add
- devices one by one with IPADDRESS param
- multiple devices with BULKIPADDRESSES param
- devices failed to get discovered using DISCOVERY_PROFILE_ID & ARE_FAILED_DISCOVERY_DEVICES param

## Example URL

```
http://localhost:8060/api/json/ncmsettings/addDevice?apiKey=********&IPADDRESS=10.5.x.x&DEVICE_BEHAVIOUR=Cisco IOS Switch&VENDOR_NAME=Cisco&SERIES=2900&MODEL=WS-C2960X-48TS-L&ISMANUALADDITION=true
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| DEVICE_BEHAVIOUR | - | No | Name the device template to which the device needs to be associated |
| ISMANUALADDITION | boolean | No | Set as true if device is added manually by the user. Set as false if it is the done by NCM automatically. |
| SERIES | - | No | Series of the device that is to be added |
| MODEL | - | No | Model of the device that is to be added |
| COLUMNNAME1 | - | No | Value of custom column if any |
| COLUMNNAME2 | - | No | Value of custom column if any |
| COLUMNNAME3 | - | No | Value of custom column if any |
| BULKIPADDRESSES | JSONArray | No | Array of ipaddresses that needs to be added in case you wish to add the multiple devices at once. |
| IPADDRESS | - | No | IPAddress of the single device that needs to added. |
| VENDOR_NAME | - | No | Name of the vendor to which the device belongs |
| DISCOVERY_PROFILE_ID | long | No | Profile Id of the Discovery profile whose failed devices needs to added |
| ARE_FAILED_DISCOVERY_DEVICES | boolean | No | Set as true to add the set of devices that failed to get discovered using snmp. DISCOVERY_PROFILE_ID is mandatory to use this param |
| TAG_ID | long | No | ID of the tag to which the device needs to categorized |

## Sample response (HTTP 200)

```json
{
  "resourceId": 607,
  "credRuleUpdate": true,
  "statusMsg": "Success",
  "Message": "Device has been added successfully. Specify credentials now.",
  "ipAddress": "10.5.X.X",
  "bulkResourceIds": [
    607
  ],
  "isSuccess": true
}
```
