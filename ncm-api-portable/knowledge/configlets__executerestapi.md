# Execute REST API — NCM REST API

- Category: Configlets
- Endpoint: execAPI
- Method: POST
- Path: /api/json/ncmconfiglets/execAPI
- Anchor: executerestapi
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/configlets.html#executerestapi

## Description

This API executes a specified REST Configlet on a target device within NCM.
It is typically used to trigger REST-based configurations or operations defined in the Configlet as actions.

## Example URL

```
http://localhost:8060/api/json/ncmconfiglets/execAPI?apiKey=********&resourceId=305&operationId=1&action=Add&apiURLParams={extraParam:value}&postJSONData={name:test_address,subnet:192.168.1.0/24}&annotation=Add%20new%20address%20object
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| resourceId | long | No | The identifier of the device on which the operation should be performed. Use this when executing on a single device. Although marked as optional, either resourceId or resourceIds must be provided for the API to function. |
| operationId | long | yes | The unique identifier of the REST Configlet being executed. operationId can be retrieved from getAllRESTOperations API |
| action | String | yes | Specifies which action should be performed for the selected Configlet. Each Configlet defines its own set of actions — for example: viewAll, add, delete, edit, etc. List of actions can be checked in getAllRESTOperations API |
| resourceIds | JSONArray | No | Used when executing the operation on multiple devices. Either resourceId or resourceIds is required, even though both are marked as optional. Note: Not all actions support multi-device execution. Please review the Configlet details before invoking the API with this parameter. |
| apiURLParams | String | No | A stringified JSON object containing additional query parameters required by the API URL for the specified Configlet. |
| mKey | String | No | The unique identifier (Managed Key) of the object on the device on which the operation is being performed. MKeys differ between vendors. Refer to the vendor’s API documentation, as well as the Configlet and action details, to determine the correct value. renderExecuteRESTAPI contains the details abour mKey for each action |
| postJSONData | String | No | The JSON body that will be sent in the API request to the device. Use the renderExecuteRESTAPI API to fetch details about the required body parameters. |
| postData | String | No | The data payload forwarded with the API call to the device. Use the renderExecuteRESTAPI API to fetch details about the required post parameters. |
| initialData | String | No | Stores the current configuration of the object before executing the Configlet. This enables comparison between the pre-execution and post-execution configurations. Use the getMKeyObjectDetails API to retrieve the current configuration. |
| annotation | String | No | Used to include additional context or notes for this particular execution. Helps identify or trace executions in the REST execution history grid. It can also assist administrators in tracking requests that require approval before execution. |

## Sample response (HTTP 200)

```json
{
 "isSuccess":true,
"NEED_APPROVAL": false,
"statusMsg":"Operation executed Successfully"
}
```
