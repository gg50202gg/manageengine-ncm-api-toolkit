# List All Devices — NCM REST API

- Category: Device
- Endpoint: listAllDevices
- Method: GET
- Path: /api/json/ncmdevice/listAllDevices
- Anchor: listalldevices
- Changes data: no (read-only)
- DEPRECATED
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#listalldevices

## Description

@Deprecated: Provides a list of all managed devices in NCM. Its an older version API where response format quite different. Use "/api/json/v2/ncmdevice/listAllDevices" as alternative.

## Example URL

```
http://localhost:8060/api/json/ncmdevice/listAllDevices?apiKey=********&SSHKEYID=101
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| SSHKEYID | long | No | ID of the SSH key |
| PROFILEID | long | No | Use this parameter to retrieve devices linked to a particular Credential Profile. The Profile ID can be found in the response of the credProfList API. |
| SEARCH_STRING | String | No | Use this parameter to search for devices by IPAddress, hostname, series, model, or DeviceType. |
| EXPORT_AS_INV_REPORT | boolean | No | Set to true if you want to export the details as Inventory Report. |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
    "total": 1,
    "records": "4",
    "page": 1,
    "rows": [
        {
            "id": 1,
            "cell": [
                1,
                true,
                "SSH",
                "Live",
                "10.5.X.X",
                "10.5.X.X",
                "Cisco Router",
                "[NA]",
                "[NA]",
                "IOS",
                "[NA]",
                "Backup__SUCCESS",
                false,
                "[NA]",
                "[NA]",
                "[NA]",
                "[NA]",
                true,
                "SUCCESS",
                false,
                true,
                "SUCCESS",
                ""
            ]
        },
        {
            "id": 2,
            "cell": [
                2,
                true,
                "SSH",
                "Live",
                "10.5.X.X",
                "10.5.X.X",
                "FortiGate Firewall Version6",
                "[NA]",
                "[NA]",
                "FortiOS",
                "[NA]",
                "Backup__SUCCESS",
                false,
                "[NA]",
                "[NA]",
                "[NA]",
                "[NA]",
                true,
                "SUCCESS",
                false,
                true,
                "SUCCESS",
                ""
            ]
... (119 lines total)
```
