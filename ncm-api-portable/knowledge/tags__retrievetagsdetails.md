# Retrieve Tags Details — NCM REST API

- Category: Tags
- Endpoint: tagsList
- Method: GET
- Path: /api/json/ncmtags/tagsList
- Anchor: retrievetagsdetails
- Changes data: no (read-only)
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/tags.html#retrievetagsdetails

## Description

Retrieves detailed information of all tags, including their names, tagID, display names and associated custom column values.

## Example URL

```
http://localhost:8060/api/json/ncmtags/tagsList?apiKey=********
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |

## Sample response (HTTP 200)

```json
{"customColName1":"Country","customColName3":"City","tags":[{"TagName":"Chennai","TagId":2701,"DisplayName":"Chennai"}],"customColName2":"Location"}
```
