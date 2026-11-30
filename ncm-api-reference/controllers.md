# NCM REST API — Controllers

文件來源：https://www.manageengine.com/network-configuration-manager/help/restapi/controllers.html （7 個 API）

## 目錄

- [Add Edit Controller](#addeditcontroller) — `POST /api/json/ncmcontrollers/addEditController`
- [Delete Controller](#deletecontroller) — `POST /api/json/ncmcontrollers/deleteController`
- [Get Controller Details](#getcontrollerdetails) — `GET /api/json/ncmcontrollers/getControllerDetails`
- [Refresh Controller Inventory](#refreshcontrollerinventory) — `POST /api/json/ncmcontrollers/refreshControllerInventory`
- [Get Controller Templates](#getcontrollertemplates) — `GET /api/json/ncmcontrollers/getControllerTemplates`
- [Get Controller Credential Fields](#getcontrollercredentialfields) — `GET /api/json/ncmcontrollers/getControllerCredentialFields`
- [List Controllers](#listcontrollers) — `GET /api/json/ncmcontrollers/listControllers`

<a id="addeditcontroller"></a>
## Add Edit Controller

- **Endpoint**: `addEditController`
- **Method**: `POST`
- **Path**: `/api/json/ncmcontrollers/addEditController`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/controllers.html#addeditcontroller

This API is used to add a new controller or edit an existing one.

**範例 URL**

```
http://localhost:8060/api/json/ncmcontrollers/addEditController?apiKey=********&controllerId=10&isEdit=true&protocol=https&ipAddress=192.168.1.100&port=443&controllerTemplate=FORTI_MANAGER&credentialMap=[{name:username,value:admin},{name:password,value:fortiSecret}]&description=Forti%20Manager%20Controller%20edit
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| controllerId | An unique identifier of the controller that is being edited. This parameter is used only while editing the controller and must be skipped while adding a new controller.<br>ncmcontrollers/listControllers API can be used to check the Controller ID | long | - | No |
| isEdit | A boolean parameter to mention whether the operation being performed is an add operation or edit operation | boolean | - | No |
| protocol | Specifies the protocol that will be used to communicate with the controller. Allowed values are http and https | - | ^(http\|https)$ | No |
| ipAddress | IP Address or Hostname of the Controller | - | ^([p{L}p{N}P{InBasicLatin}s.:-_])+$ | yes |
| port | Specifies any specific port on which the controller can be connected. | int | - | No |
| controllerTemplate | Template of the controller which specifies the Vendor and also helps NCM determine the process to login and communicate with the controller. At the time of this documentation, NCM supports 2 controllers (Arista CVP and Forti Manager) | - | ^(ARISTA_CVP\|FORTI_MANAGER)$ | yes |
| credentialMap | A JSON Array of JSON Object with credential details. Each object in the array will contains the name and value of the credential parameter | JSONArray | - | yes |
| description | A short Description for the Controller | - | ^([p{L}p{N}P{InBasicLatin}.!:#$s-_',])+$ | No |

**範例回應** (HTTP 200)

```json
{"statusMsg":"Device Added Successfully","isSuccess":true}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="deletecontroller"></a>
## Delete Controller

- **Endpoint**: `deleteController`
- **Method**: `POST`
- **Path**: `/api/json/ncmcontrollers/deleteController`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/controllers.html#deletecontroller

This API is used to delete the specified controller

**範例 URL**

```
http://localhost:8060/api/json/ncmcontrollers/deleteController?apiKey=********&controllerId=10
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| controllerId | An unique identifier of the controller on which the operation is performed.<br>ncmcontrollers/listControllers API can be used to check the Controller ID. | long | - | yes |

**範例回應** (HTTP 200)

```json
{"statusMsg":"Deleted Successfully","isSuccess":true}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getcontrollerdetails"></a>
## Get Controller Details

- **Endpoint**: `getControllerDetails`
- **Method**: `GET`
- **Path**: `/api/json/ncmcontrollers/getControllerDetails`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/controllers.html#getcontrollerdetails

Retrieves the details of specified controller. Including name, description, connection parameters, credentials etc

**範例 URL**

```
http://localhost:8060/api/json/ncmcontrollers/getControllerDetails?apiKey=********&controllerId=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| controllerId | An unique identifier of the controller on which the operation is performed<br>ncmcontrollers/listControllers API can be used to check the Controller ID | long | - | yes |

**範例回應** (HTTP 200)

```json
{
    "controllerTemplate": "FORTI_MANAGER",
    "protocol": "https",
      "port": 8030,
    "credentials": {
        "passwd": "PASSWORD_CANT_BE_SHOWN_FOR_SECURITY_PURPOSE",
        "user": "manager"
    },
    "ipAddress": "1.1.1.1",
    "description": "Forti Manager Controller",
    "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="refreshcontrollerinventory"></a>
## Refresh Controller Inventory

- **Endpoint**: `refreshControllerInventory`
- **Method**: `POST`
- **Path**: `/api/json/ncmcontrollers/refreshControllerInventory`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/controllers.html#refreshcontrollerinventory

This API is used to fetch all the devices from the controller and add them to NCM.

**範例 URL**

```
http://localhost:8060/api/json/ncmcontrollers/refreshControllerInventory?apiKey=********&controllerId=101
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| controllerId | An unique identifier of the controller on which the operation is performed<br>ncmcontrollers/listControllers API can be used to check the Controller ID | long | - | yes |

**範例回應** (HTTP 200)

```json
{
    "statusMsg": "The selected operation is in progress, please check after sometime",
    "isSuccess": true
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getcontrollertemplates"></a>
## Get Controller Templates

- **Endpoint**: `getControllerTemplates`
- **Method**: `GET`
- **Path**: `/api/json/ncmcontrollers/getControllerTemplates`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/controllers.html#getcontrollertemplates

This API retrieves all the supported Controller Templates

**範例 URL**

```
http://localhost:8060/api/json/ncmcontrollers/getControllerTemplates?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |

**範例回應** (HTTP 200)

```json
{
    "controllerTemplates": [
        {
            "displayName": "Arista CVP",
            "name": "ARISTA_CVP"
        },
        {
            "displayName": "Forti Manager",
            "name": "FORTI_MANAGER"
        }
    ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="getcontrollercredentialfields"></a>
## Get Controller Credential Fields

- **Endpoint**: `getControllerCredentialFields`
- **Method**: `GET`
- **Path**: `/api/json/ncmcontrollers/getControllerCredentialFields`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/controllers.html#getcontrollercredentialfields

This API is used to retrieve the credential fields for specified template. Each vendor have their own set of credentials. It provide details about the name of credential parameter along with its type, whether it is mandatory or not, if its a sensitive parameter or not.

**範例 URL**

```
http://localhost:8060/api/json/ncmcontrollers/getControllerCredentialFields?apiKey=********&controllerTemplate=FORTI_MANAGER
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| controllerTemplate | An unique identifier of the controller template on which the operation is performed<br>ncmcontrollers/getControllerTemplates API can be used to check the Template ID | - | ^(ARISTA_CVP\|FORTI_MANAGER)$ | yes |

**範例回應** (HTTP 200)

```json
{
    "credentialFields": [
        {
            "paramOrder": 1,
            "isUserInput": true,
            "paramDisplayName": "User ID",
            "isSensitive": false,
            "dataType": "STRING",
            "paramName": "user",
            "category": "VALUE",
            "required": true
        },
        {
            "paramOrder": 2,
            "isUserInput": true,
            "paramDisplayName": "Password",
            "isSensitive": true,
            "dataType": "PASSWORD",
            "paramName": "passwd",
            "category": "VALUE",
            "required": true
        }
    ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute

<a id="listcontrollers"></a>
## List Controllers

- **Endpoint**: `listControllers`
- **Method**: `GET`
- **Path**: `/api/json/ncmcontrollers/listControllers`
- **文件**: https://www.manageengine.com/network-configuration-manager/help/restapi/controllers.html#listcontrollers

This API retrieves a paginated list of all the controllers that have been added to NCM

**範例 URL**

```
http://localhost:8060/api/json/ncmcontrollers/listControllers?apiKey=********
```

**參數**

| Param Name | Description | Data Type | Regex | Is Mandatory |
|---|---|---|---|---|
| apiKey | API Key to access your server. | - | - | Yes |
| jqgrid_id | jqgrid_id = NCMControllersList<br>Unique identifier for the jqGrid instance. | String | - | No |
| jqgridLoad | For Example, jqgridLoad = true <br>Set to true to enable jqGrid data loading. | boolean | - | No |
| _search | Set to true if the current request is for searching or filtering data; otherwise, set to false. | boolean | - | No |
| sidx | For Example, sidx = NCMControllers__IP_ADDRESS<br>The column used to sort the data (server-side sorting). For valid sidx values, please refer to the table below. | String | - | No |
| searchOper | The search operator for simple search (e.g., eq for equals, ne for not equals, bw for begins with). Used for single-field searches. | String | - | No |
| sort | For Example, sort = asc<br>The sort order for the data. Valid values are asc (ascending) or desc (descending). | String | - | No |
| searchString | The value to search for in a simple (single-field) search. Used with searchField and searchOper. This value is provided by the user (for example, the text or content they want to search). | String | - | No |
| searchField | For Example, searchField = NCMControllers__IP_ADDRESS<br>The column on which to perform a simple search. Used together with searchString and searchOper. For valid searchField values, please refer to the table below. | String | - | No |
| filters | For Example, filters = {"groupOp":"AND","rules":[{"field":"NCMControllers__IP_ADDRESS","op":"cn","data":"Filter Input"}]}<br>A JSON-encoded string containing advanced multi-field filter criteria generated by jqGrid’s toolbar or multi-search feature. For valid filter values, please refer to the table below. | String | - | No |
| rows | For Example, rows=25<br>The number of rows to retrieve per page (page size). Controls pagination in jqGrid. Default page size options are 25, 50, 100, 150, 200, 300, 400, and 500. | int | - | No |
| page | The page number to retrieve. Page count is calculated as: Total number of records ÷ Records per page. The API response provides the total number of records.<br>For example:<br>Starting data count = (Page − 1) × Size + 1<br>Ending data count = Page × Size<br>Example calculation (Page = 11, Size = 100):<br>Starting data count = (11 − 1) × 100 + 1 = 1001<br>Ending data count = 11 × 100 = 1100 | int | - | No |

**NCM Grid Column Index**

- Column Value: NCMControllers__IP_ADDRESS, Column Index: NCMControllers__IP_ADDRESS, Sortable: Yes, Search: Yes
- Column Value: NCMControllers__PORT, Column Index: NCMControllers__PORT, Sortable: Yes, Search: Yes
- Column Value: NCMControllers__DESCRIPTION, Column Index: NCMControllers__DESCRIPTION, Sortable: Yes, Search: Yes
- Column Value: NCMControllers__CONTROLLER_TEMPLATE, Column Index: NCMControllers__CONTROLLER_TEMPLATE, Sortable: Yes, Search: Yes
- Column Value: action, Column Index: action, Sortable: Yes, Search: No

**範例回應** (HTTP 200)

```json
{
    "total": 1,
    "records": "1",
    "page": 1,
    "rows": [
        {
            "NCMControllers__CONTROLLER_TEMPLATE": "FORTI_MANAGER",
            "NCMControllers__IP_ADDRESS": "1.1.1.1",
            "NCMControllers__DESCRIPTION": "Forti Manager Controller",
            "NCMControllers__PORT": "8030",
            "id": "1"
        }
    ]
}
```

> Rate limit: 100 requests per minute. Exceeding this limit will block requests for 1 minute
Quick LinksRelated Products
<div
