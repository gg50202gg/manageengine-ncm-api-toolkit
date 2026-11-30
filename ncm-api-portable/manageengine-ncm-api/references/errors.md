# NCM / OpManager REST API 錯誤碼

來源：https://www.manageengine.com/network-monitoring/help/common-json-errors.html （2026-11-30 抓取）

**重點：錯誤通常仍回 HTTP 200**，回應內容是 `{"error": {"message": "...", "errorcode": "..."}}`。判斷成功與否要看內容，不能只看 HTTP 狀態碼。

| 錯誤碼 | 說明 | 範例訊息 |
|---|---|---|
| `DATATYPE_NOT_MATCHED` | Triggered when the provided parameter type doesn't match the expected type. | The parameter 'deviceId' must be of integer type. |
| `LESS_THAN_MIN_OCCURANCE` | Occurs when a required parameter is missing or appears fewer times than required. | The parameter 'deviceIds' is mandatory and must have at least 1 occurrence. |
| `MORE_THAN_MAX_OCCURANCE` | Occurs when a parameter appears more times than allowed. | The parameter 'deviceIds' must have at most only 5 occurrences. |
| `LESS_THAN_MIN_LENGTH` | Occurs when the input value is shorter than the required minimum length. | The parameter 'username' must have a minimum length of 3. |
| `MORE_THAN_MAX_LENGTH` | Occurs when the input value exceeds the allowed maximum length. | The parameter 'description' must have a maximum length of 200. |
| `XSS_DETECTED` | Occurs when the input contains potentially malicious or unsafe content (XSS). | Illegal input detected on the parameter 'comments'. |
| `PATTERN_NOT_MATCHED` | Occurs when the parameter value doesn’t match the defined regex pattern. | The input specified for the parameter 'email' does not match the required pattern. |
| `UNABLE_TO_PARSE_DATA_TYPE` | Occurs when the system fails to parse a parameter into its expected data type. | The parameter 'port' must be of integer type. |
| `OUT_OF_RANGE` | Occurs when the parameter value is outside the defined numeric or logical range. | The value of parameter 'age' does not fall within the expected range. |
| `EMPTY_VALUE_NOT_ALLOWED` | Occurs when a parameter is provided but its value is empty. | The parameter 'deviceName' should not be empty. |
| `EXTRA_PARAM_FOUND` | Occurs when a request contains parameters not defined or expected by the API. | Irrelevant parameter found in the request. |
| `URL_RULE_NOT_CONFIGURED` | Triggered when the requested URL does not match any configured API endpoint. | The specified URL is invalid. |
| `JSON_PARSE_ERROR` | Occurs when the JSON body cannot be parsed due to syntax or format errors. | Error while parsing 'deviceDetails' JSON data. |
| `ARRAY_SIZE_OUT_OF_RANGE` | Occurs when an array parameter size is outside the allowed range. | The size of 'deviceIds' should be in the range 1-10. |
| `URL_ACTION_PARAM_MISSING` | Occurs when a required query or form parameter is missing in the request. | The parameter 'action' is required to process the request. |
| `URL_ROLLING_THROTTLES_LIMIT_EXCEEDED` | Occurs when the same API is accessed too frequently and exceeds the throttling limit. | The API throttling limit has been exceeded. Please try again later. |
| `INVALID_METHOD` | Occurs when the request uses an unsupported HTTP method (e.g., using GET instead of POST). | Invalid request method. |
| `INVALID_VALUE_NOT_ALLOWED` | Occurs when a parameter value is invalid, such as out of an allowed enum list. | Invalid value specified for the parameter 'status'. |
| `INVALID_FILE_EXTENSION` | Occurs when the uploaded file has an unsupported file extension. | Invalid file extension. |
| `UNMATCHED_FILE_CONTENT_TYPE` | Occurs when the uploaded file's MIME type doesn’t match expected types. | Unsupported file type detected. |
| `FILE_SIZE_MORE_THAN_ALLOWED_SIZE` | Occurs when the uploaded file exceeds the maximum allowed size limit. | The size of the file is greater than the maximum allowed size(1024 KB). |
| `EMPTY_FILE_NOT_ALLOWED` | Occurs when an uploaded file has zero bytes. | The uploaded file is empty. |
| `INVALID_CSRF_TOKEN` | Triggered when the CSRF token is invalid or expired. Applies only to browser-based requests. | Problem in processing the request. Reload the page and try again. |
| `DEMO_NOT_ALLOWED` | Indicates that certain APIs or operations are disabled in the demo version. | This feature is disabled in the demo version. |
| `URL_INVALID` | Indicates that the requested URL is invalid or restricted under current settings. | The requested API endpoint is not valid. |
| `REST_API_NOT_ALLOWED` | Indicates that REST API usage has been disabled for the current user or setup. | REST API access is disabled for this user. |
| `AUTHORIZATION_FAILED` | Occurs when a user attempts to perform an unauthorized action. | The user is not authorized to perform this action. |
| `AUTHENTICATION_FAILURE` | Occurs when authentication credentials (such as API key or token) are invalid. | Authentication failed. Invalid credentials or expired session. |
