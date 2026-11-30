# Devices And Columns Of Device Type — NCM REST API

- Category: Reports
- Endpoint: getDevicesAndColumnsOfDevType
- Method: GET
- Path: /api/json/ncmreports/getDevicesAndColumnsOfDevType
- Anchor: devicesandcolumnsofdevicetype
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/reports.html#devicesandcolumnsofdevicetype

## Description

Get Devices and Columns for Custom Hardware Inventory Report of a Particular Device Template

## Example URL

```
http://localhost:8060/api/json/ncmreports/getDevicesAndColumnsOfDevType?apiKey=********&TYPEID=109
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| TYPEID | long | No | Personality Id for the specific device template to get its associated columns and devices |

## Sample response (HTTP 200)

```json
{
  "columnNames": {
    "SERIES": "SERIES",
    "IMAGEFILENAME": "IMAGEFILENAME",
    "SERIALNUMBER": "SERIALNUMBER",
    "COLUMNVALUE1": "Location",
    "COLUMNVALUE2": "Customer",
    "COLUMNVALUE3": "Custom Column 3",
    "MODEL": "Model",
    "SYSTEMLOCATION": "SYSTEMLOCATION",
    "MACADDRESS": "MACADDRESS",
    "DISPLAYTYPE": "DISPLAYTYPE",
    "OSVERSION": "OSVERSION",
    "SYSTEMDESCRIPTION": "SYSTEMDESCRIPTION",
    "ADDRESS": "IPADDRESS",
    "RESOURCENAME": "RESOURCENAME",
    "OSTYPE": "OSTYPE",
    "SYSTEMCONTACT": "SYSTEMCONTACT"
  },
  "devices": [
    {
      "resourceId": "54xx",
      "resourceName": "10.5.x.x"
    }
  ]
}
```
