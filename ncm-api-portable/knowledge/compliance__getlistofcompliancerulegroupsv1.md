# Get List of Compliance Rule Groups v1 — NCM REST API

- Category: Compliance
- Endpoint: getComplianceGroupsV1
- Method: GET
- Path: /api/json/ncmcompliance/getComplianceGroups
- Anchor: getlistofcompliancerulegroupsv1
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/compliance.html#getlistofcompliancerulegroupsv1

## Description

Returns complete list of compliance groups

## Example URL

```
http://localhost:8060/api/json/ncmcompliance/getComplianceGroups?apiKey=********&hideStandard=true
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| hideStandard | boolean | No | Boolean value indicating if standard items are to be hidden in the result data |

## Sample response (HTTP 200)

```json
{
    "total": 1,
    "records": "3",
    "page": 1,
    "rows": [
        {
            "id": 303,
            "cell": [
                303,
                "Test RG 2",
                "[NA]",
                "admin",
                "admin",
                "[NA]"
            ]
        },
        {
            "id": 305,
            "cell": [
                305,
                "Test Rule group",
                "[NA]",
                "admin",
                "admin",
                "[NA]"
            ]
        },
        {
            "id": 302,
            "cell": [
                302,
                "Test rule group",
                "test description",
                "admin",
                "admin",
                "[NA]"
            ]
        }
    ]
}
```
