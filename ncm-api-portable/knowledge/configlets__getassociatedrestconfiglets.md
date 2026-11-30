# Get Associated REST Configlets — NCM REST API

- Category: Configlets
- Endpoint: getRESTListActions
- Method: GET
- Path: /api/json/ncmconfiglets/getRESTListActions
- Anchor: getassociatedrestconfiglets
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/configlets.html#getassociatedrestconfiglets

## Description

This API retrieves the list of REST Configlets associated with a specific device.
It returns only those Configlets that are marked as favorites and are categorized as LIST, which are visible under the Object Explorer section of the Device Snapshot page.
To retrieve the complete list of available Configlets, use the getAllRESTOperations API.

## Example URL

```
http://localhost:8060/api/json/ncmconfiglets/getRESTListActions?apiKey=********&resourceId=305
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| resourceId | long | yes | The identifier of the device on which the operation should be performed. |

## Sample response (HTTP 200)

```json
{
    "operations": [
        {
            "mkey": "octets",
            "subAction": {
                "grid_id": "HPEAruba_authorized_server",
                "rowActions": [
                    {
                        "mkey": "octets",
                        "KEY": "Delete",
                        "NAME": "Delete"
                    }
                ],
                "headerActions": [
                    {
                        "mkey": "octets",
                        "KEY": "Add",
                        "NAME": "Add"
                    }
                ]
            },
            "operationId": 1,
            "operationName": "Authorized Server",
            "fav": true
        },
        {
            "mkey": "id",
            "subAction": {
                "grid_id": "HPEAruba_ports",
                "rowActions": [
                    {
                        "mkey": "id",
                        "KEY": "Edit",
                        "NAME": "Edit"
                    }
                ],
                "headerActions": []
            },
            "operationId": 2,
            "operationName": "Port Properties",
            "fav": true
        }
    ],
    "isSuccess": true
}
```
