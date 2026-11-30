# Get NCM Non Inventory Devices From OPM — NCM REST API

- Category: Device
- Endpoint: getNcmNonInventoryDevicesFromOpm
- Method: GET
- Path: /api/json/ncmdevice/getNcmNonInventoryDevicesFromOpm
- Anchor: getncmnoninventorydevicesfromopm
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#getncmnoninventorydevicesfromopm

## Description

This API retrieves details of devices that have been added to OPM but are not yet present in NCM. The response includes devices from the following categories: Switch, Router, Wireless, Firewall, Unknown, and LoadBalancer. For each device, information such as IP address, hostname, category, and device type is returned.

## Example URL

```
http://localhost:8060/api/json/ncmdevice/getNcmNonInventoryDevicesFromOpm?apiKey=********
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |

## Sample response (HTTP 200)

```json
[
    {
        "ipaddress": "10.5.X.X",
        "HOSTNAME": "10.5.X.X",
        "CATEGORY": "Unknown",
        "DEVICETYPE": "PaloAlto Firewall"
    },
    {
        "ipaddress": "10.5.X.X",
        "HOSTNAME": "10.5.X.X",
        "CATEGORY": "Unknown",
        "DEVICETYPE": "ArubaOS-CX Switch"
    },
    {
        "ipaddress": "10.5.X.X",
        "HOSTNAME": "10.5.X.X",
        "CATEGORY": "Unknown",
        "DEVICETYPE": "Arista Data Center Switch"
    },
    {
        "ipaddress": "10.5.X.X",
        "HOSTNAME": "10.5.X.X",
        "CATEGORY": "Unknown",
        "DEVICETYPE": "HPE ArubaOS Switch"
    },
    {
        "ipaddress": "10.5.X.X",
        "HOSTNAME": "10.5.X.X",
        "CATEGORY": "Unknown",
        "DEVICETYPE": "PFSense"
    },
    {
        "ipaddress": "10.5.X.X",
        "HOSTNAME": "10.5.X.X",
        "CATEGORY": "Router",
        "DEVICETYPE": "Cisco 2900 IS Series"
    }
]
```
