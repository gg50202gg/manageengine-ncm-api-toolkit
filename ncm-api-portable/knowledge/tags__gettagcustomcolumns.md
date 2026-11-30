# Get Tag Custom Columns — NCM REST API

- Category: Tags
- Endpoint: getTagCustomColumnDetails
- Method: GET
- Path: /api/json/ncmtags/getTagCustomColumnDetails
- Anchor: gettagcustomcolumns
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/tags.html#gettagcustomcolumns

## Description

Retrieves the default details of the custom columns

## Example URL

```
http://localhost:8060/api/json/ncmtags/getTagCustomColumnDetails?apiKey=********
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |

## Sample response (HTTP 200)

```json
{"customColName1":"Country","customColName3":"City","customColName2":"Location"}
```
