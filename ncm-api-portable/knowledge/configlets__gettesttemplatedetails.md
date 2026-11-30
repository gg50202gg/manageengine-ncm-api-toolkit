# Get TEST Template Details — NCM REST API

- Category: Configlets
- Endpoint: getRESTTemplateDetails
- Method: GET
- Path: /api/json/ncmconfiglets/getRESTTemplateDetails
- Anchor: gettesttemplatedetails
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/configlets.html#gettesttemplatedetails

## Description

This API retrieves detailed information for a specific REST template.
The response includes key attributes such as:
Template name and description
Associated vendor and base OS version
To view credential parameters for a specific template, refer to the getRestAPICredentials API.
To view rest configlets for a specific template, refer to the getRESTConfigletDetails API.

## Example URL

```
http://localhost:8060/api/json/ncmconfiglets/getRESTTemplateDetails?apiKey=********&restTemplateId=101
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| restTemplateId | long | yes | The unique identifier of the REST template for which details are being fetched. restTemplateId can be retrieved from getAllRESTTemplates API |

## Sample response (HTTP 200)

```json
{
    "restEnabled": true,
    "restTemplateId": 1,
    "restBaseUrl": "",
    "restVendor": "Fortinet",
    "restDesc": "This device template is derived from FortiOS REST API version v6.0.4. Few APIs that are added / enhanced in this template may not work in the older versions.",
    "restDisplayName": "FortiOS REST API",
    "restBaseVersion": "6.0.4",
    "restName": "FortiOS"
}
```
