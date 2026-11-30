# Associate Tag to Resource — NCM REST API

- Category: Tags
- Endpoint: associateTagtoResource
- Method: POST
- Path: /api/json/ncmtags/associateTagtoResource
- Anchor: associatetagtoresource
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/tags.html#associatetagtoresource

## Description

Associates a specific tag with a single resource

## Example URL

```
http://localhost:8060/api/json/ncmtags/associateTagtoResource?apiKey=********&TAG_ID=501&RESOURCEID=1001
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| TAG_ID | long | No | The unique identifier of the tag to be associated with the selected resource |
| RESOURCEID | long | No | The unique identifier of the resource to which the tag will be applied |

## Sample response (HTTP 200)

```json
{"statusMsg":"Device Associated with Tag successfully.","isSuccess":true}
```
