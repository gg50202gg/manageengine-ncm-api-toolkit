# Update Device Group — NCM REST API

- Category: Device
- Endpoint: addDeviceGroup
- Method: POST
- Path: /api/json/ncmdevice/addDeviceGroup
- Anchor: updatedevicegroup
- Changes data: YES - requires explicit user confirmation before calling
- Doc: https://www.manageengine.com/network-configuration-manager/help/restapi/rest-api-ncm.html#updatedevicegroup

## Description

This API allows you to create a new Device Group or edit an existing Device Group by either selecting individual existing devices (using SpecificDeviceCriteria), including existing device groups as subgroups (SubGroup), or by specifying multiple selection criteria across various fields. Criteria options include Hostname, IP Address, Vendor, Device Type, Series, Model, OS Type, OS Version, System Location, System Description, System Contact, Backup Status, Startup-Running Conflict, Compliance Status, and Custom Column Values.
Note:
1. To retrieve information about existing devices, device groups, and available fields for criteria formation, use the getNCMDeviceSelectionDetails API.
2. To retrieve details of a specific device group that needs to be updated, use the deviceGroupEditPreRender API.
3. The parameter IS_EDIT_VIEW determines the intended operation for the Device Group, indicating whether the request is to add a new group or update an existing one.

## Example URL

```
http://localhost:8060/api/json/ncmdevice/addDeviceGroup?apiKey=********&IS_EDIT_VIEW=true&DEVICE_GROUP_NAME="Chennai DG"&DG_DESCRIPTION="Chennai DG"&ComponentSelection="SpecificDeviceCriteria"&SELECTEDDEVICES=[101,102,103]&GLOBAL_DEVICE_GROUP=false&isDistribute=false&TAG_ID=2&DEVICE_GROUP_ID=307
```

## Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| apiKey | - | Yes | API Key to access your server. |
| SELECTEDDEVICES | JSONArray | No | Resource ids of the devices - If ComponentSelection set to SpecifiDeviceCriteria, then this param will have an array of Resource Ids, and they can be obtained from getNCMDeviceSelectionDetails API. |
| SELECTEDDEVICEGROUPS | JSONArray | No | IDs of the device groups - If ComponentSelection set to SubGroup, then this param will have an array of Device Group Ids, and they can be obtained from getNCMDeviceSelectionDetails API. |
| DEVICE_GROUP_ID | long | No | ID of the device group. This value can be obtained from the response of getDeviceGroupsList API. |
| DEVICE_GROUP_NAME | - | No | Name of the device group to be added/updated. |
| DG_DESCRIPTION | - | No | Description of the device group to be added/updated. |
| GLOBAL_DEVICE_GROUP | boolean | No | This boolean value specifies the visibility or ownership of a device group—whether it is global (visible to all users) or private (visible only to the user who created it). Note: 1. Only public groups will be available for compliance status. 2. Once a group is made public it can't be changed to private. |
| IS_EDIT_VIEW | boolean | No | This boolean value indicates the type of operation to be performed on the Device Group, specifying whether the action is to add a new group or edit an existing one. |
| ComponentSelection | - | yes | Component Selection - The value may be set to SpecificDeviceCriteria, SubGroup, or DeviceByCriteria. This option determines the method for creating a device group: by selecting individual devices, including existing device groups, or specifying criteria-based selection. |
| QUERYID | long | No | Query ID - This value is required only when updating (editing) an existing device group. This value can be obtained from QUERYID filed from the response of deviceGroupEditPreRender API. |
| TAG_ID | long | No | For device group addition, this parameter associates the specified TAG to the Device Group only if the user does not already have any TAG assigned. For device group editing, this parameter allows reassociation to the provided TAG from the existing TAG. However, associating a TAG to device groups that do not already have a TAG is not permitted. Note: The TAG_ID can be retrieved from the response of the listAllTags API. |
| CRITERIA_LIST | JSONArray | No | When ComponentSelection is set to DeviceByCriteria, this parameter should contain a list of JSON objects representing the selection criteria. Notes: - Each JSON object must include four fields: Comparator, Field, Condition, and Value. - The valid options for Field and Condition can be referenced from the parameters and condition fields in the response of the getNCMDeviceSelectionDetails API. - Comparator value can be either "and" or "or". Example: [{"Comparator":"and","Field":"RESOURCENAME","Condition":"LIKE","Value":"Cisco"},{"Comparator":"or","Field":"VENDORNAME","Condition":"LIKE","Value":"Cisco"},{"Comparator":"or","Field":"DISPLAYTYPE","Condition":"LIKE","Value":"Cisco"}] |
| isDistribute | boolean | No | This parameter is relevant only for enterprise editions (Central) and specifies whether the device group created in Central should be added to all Probes. Note that distribution to probes is permitted only when adding a group; it is not allowed when editing an existing group. |
| ncmProbeId / eeProbeID | String | No | For NCM Probe Id : ncmProbeId = <NAME>View Details For OpManager Probe Id : eeProbeId = <probeId>View Details The ncmProbeId / eeProbeId parameter is used to retrieve the respective probe details from the Central server. Note: If you send this API from the Central server to retrieve the probe details, the ncmProbeId/eeProbeId parameter is mandatory. |

## Sample response (HTTP 200)

```json
{
  "statusMsg": "Device group Core Devices updated successfully",
  "isSuccess": true
}
```
