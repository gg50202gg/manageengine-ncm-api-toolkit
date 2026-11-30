# Generate Application Token — NCM REST API

- Category: PAM
- Endpoint: generateAppToken
- Method: POST
- Path: /api/json/pam/generateAppToken
- Anchor: generateapplicationtoken
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/pam.html#generateapplicationtoken

## Description

Generates a token in NCM to be provided to PAM for integration

## Example URL

```
http://localhost:8060/api/json/pam/generateAppToken?apiKey=********
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |

## Sample response (HTTP 200)

```json
{
    "statusMsg": "Successfully generated PAM Auth Token",
    "isSuccess": true
}
```
