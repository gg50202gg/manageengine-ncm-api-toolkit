# Retrieve Tag Name — NCM REST API

- Category: Tags
- Endpoint: getTagName
- Method: GET
- Path: /api/json/ncmtags/getTagName
- Anchor: retrievetagname
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/tags.html#retrievetagname

## Description

Retrieves the name of a specific tag based on its unique identifier

## Example URL

```
http://localhost:8060/api/json/ncmtags/getTagName?apiKey=********&TAG_ID=101
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| TAG_ID | long | yes | The unique identifier of the tag whose name needs to be fetched |

## Sample response (HTTP 200)

```json
{"tagDisplayName":"Chennai","tagName":"Chennai","isSuccess":true}
```
