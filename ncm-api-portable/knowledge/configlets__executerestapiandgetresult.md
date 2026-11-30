# Execute REST Api and Get Result — NCM REST API

- Category: Configlets
- Endpoint: execAPIAndGetResult
- Method: POST
- Path: /api/json/ncmconfiglets/execAPIAndGetResult
- Anchor: executerestapiandgetresult
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/configlets.html#executerestapiandgetresult

## Description

This API functions similarly to the execAPI API but is designed specifically for Configlets where the device response is returned in CLI format.
In NCM, it is primarily used for Arista-related Configlets.
For all other Configlets, use the execAPI API instead.

## Example URL

```
http://localhost:8060/api/json/ncmconfiglets/execAPIAndGetResult?apiKey=********&resourceId=305&operationId=15&action=Add&postJSONDataname:test_address,subnet:192.168.1.0/24}
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| resourceId | long | No | The identifier of the device on which the operation should be performed. |
| operationId | long | yes | The unique identifier of the REST Configlet being executed. operationId can be retrieved from getAllRESTOperations API |
| action | String | yes | Specifies which action should be performed for the selected Configlet. Each Configlet defines its own set of actions. List of actions can be checked in getAllRESTOperations API |
| postJSONData | String | No | The JSON body that will be sent in the API request to the device. Use the renderExecuteRESTAPI API to fetch details about the required body parameters. |

## Sample response (HTTP 200)

```json
{
    "devResponse": {
        "statusMsg": "",
        "response": "Actual device response redacted due to security reasons",
        "isSuccess": true
    },
    "isSuccess": true
}
```
