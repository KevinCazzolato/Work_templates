# Informatica IDMC Connection Test

This script accesses IDMC through an Azure technical user, retrieves the external connections visible to the user and runs a test for each one. It then saves the results to a CSV file.

## Assumptions
I assumed that: 
- the process is run with a technical user
- the responses to the calls are consistent with the REST API 2025 documentation provided by Informatica
- the error object does not return 200 


## Requirements
- python
- Valid and authorized Azure and Informatica credentials

## Configuration

Open `data/credential.yaml` and replace the `placeholder` values with the data of your own environment. 

## Installation and execution

From this folder (`Work_templates/test_connection`), install the dependencies:

```bash
python -m pip install -r requirements.txt
```

Start the check:

```bash
python src/main.py
```

## Result

The report is written to `data/connection_test.csv`, with `;` separator and UTF-8 encoding with BOM. It contains the connection fields (ID, name, agent, runtime environment and type) and the test outcome (code, message and result type). The file is overwritten on every run.

In case of authentication or API access errors, check the credentials, `org_id`, API URL and user permissions; HTTP login errors also report the text returned by the server.
