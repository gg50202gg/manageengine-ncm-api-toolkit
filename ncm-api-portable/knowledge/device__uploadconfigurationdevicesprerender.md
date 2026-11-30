# Upload Configuration Devices Prerender — NCM REST API

- Category: Device
- Endpoint: uploadConfigDevicesPrerender
- Method: GET
- Path: /api/json/ncmdevice/uploadConfigDevicesPrerender
- Anchor: uploadconfigurationdevicesprerender
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#uploadconfigurationdevicesprerender

## Description

This API retrieves preliminary details for the specified devices, such as hostnames and common labels that can be used later when uploading configurations via the uploadConfigDevices API. If only a single device is specified, it also provides any unsupported download operations for that device. By using LabelIDs obtained from the response along with the ResourceIDs, you can fetch details of associated configurations through the labelConfigDetails API.
In summary, this API returns the list of common labels available across the specified devices. If no common label exists, an empty list is returned.

## Example URL

```
http://localhost:8060/api/json/ncmdevice/uploadConfigDevicesPrerender?apiKey=********&RESOURCEIDS=[305,306,307]
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| RESOURCEIDS | JSONArray | No | Resource ids of the devices |

## Sample response (HTTP 200)

```json
{
  "NOT_SUPPORTED_DOWNLOAD_OPERATIONS": [],
  "RESOURCENAME_LIST": [
    "10.5.X.X",
    "10.5.X.X"
  ],
  "DOWNLOADLABELDATA": [
    {
      "LABEL_ID": 1,
      "LABEL_NAME": "BASELINE"
    }
  ]
}
```
