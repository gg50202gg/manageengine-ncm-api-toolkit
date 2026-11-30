# Get Device Interfaces — NCM REST API

- Category: Device
- Endpoint: getV2DevInterfaces
- Method: GET
- Path: /api/json/ncmdevice/getV2DevInterfaces
- Anchor: getdeviceinterfaces
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#getdeviceinterfaces

## Description

This API is used the fetch the details of interfaces of a specified device, including Interface Name, IP Address, Type, Admin Status, Operation Status, In Speed, Out Speed, NetMask and MACAddress.

## Example URL

```
http://localhost:8060/api/json/ncmdevice/getV2DevInterfaces?apiKey=********&deviceId=305
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| deviceId | long | yes | Resource id of the device |

## Sample response (HTTP 200)

```json
{
    "total": 1,
    "records": "15",
    "page": 1,
    "rows": [
        {
            "id": 31,
            "cell": [
                31,
                "Backplane-GigabitEthernet0/3",
                "[NA]",
                "ethernet-csmacd",
                "Up",
                "Up",
                "1 Gbps",
                "NA",
                "NA",
                "44 d3 ca 39 42 c3"
            ]
        },
        {
            "id": 35,
            "cell": [
                35,
                "Embedded-Service-Engine0/0",
                "[NA]",
                "ethernet-csmacd",
                "Down",
                "Down",
                "10 Mbps",
                "NA",
                "NA",
                "00 00 00 00 00 00"
            ]
        },
        {
            "id": 32,
            "cell": [
                32,
                "GigabitEthernet0/0",
                "10.5.X.X",
                "ethernet-csmacd",
                "Up",
                "Down",
                "1 Gbps",
                "NA",
                "10.5.X.X",
                "44 d3 ca 39 42 c0"
            ]
        },
        {
            "id": 33,
            "cell": [
                33,
                "GigabitEthernet0/1",
                "10.5.X.X",
                "ethernet-csmacd",
                "Up",
                "Down",
                "999.999 Mbps",
... (232 lines total)
```
