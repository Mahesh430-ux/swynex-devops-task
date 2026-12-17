# SWYNEX DevOps Assignment

## 1. Project Overview

This project demonstrates a basic data-validation workflow using Python, CSV, JSON, and Git branching.

The project uses synthetic sample data containing 24 records.

The objective is to validate input data, reject invalid records, generate validated output, maintain test evidence, and demonstrate a controlled Git release workflow.

## 2. Tools Used

- Python 3
- CSV and JSON
- Git
- Linux / Ubuntu
- Bash
- Git pre-receive hook

## 3. Project Structure

- data/original/: Original input files.
- data/output/: Working and validated CSV files.
- data/output/test-fixtures/: Invalid and empty test inputs.
- scripts/: Python validation script.
- validation/: Validation test results.
- evidence/: Test execution logs.
- docs/: Workflow documentation.

## 4. Input Data

The synthetic dataset contains 24 records and five fields:

- run_id
- stage
- status
- duration_seconds
- version

## 5. Validation Process

Run the validator:

    python3 scripts/validate.py data/original/practice-data.csv data/output/validated-data.csv

The script checks:

- Required CSV headers.
- Missing values.
- Duplicate run IDs.
- Allowed stage values.
- Allowed status values.
- Positive integer duration.
- Version format.

Successful validation generates an output CSV.

Invalid input is rejected with an error message and a nonzero exit code.

## 6. Validation Results

| Test | Description | Result |
|---|---|---|
| T01 | Normal input | PASS |
| T02 | Empty input | PASS |
| T03 | Invalid duration | PASS |

Evidence is stored in the evidence directory.

## 7. Git Branching Strategy

The project uses four branches:

- main
- develop
- feature/data-validation
- release/v1.0

The feature branch is merged into develop.

The release branch is created from develop.

After final validation, the release is merged into main.

A Git tag named v1.0 identifies the release.

## 8. Branch Protection

A local bare Git repository simulates a central Git server.

A pre-receive hook rejects unapproved pushes to main and release branches.

The approved push option demonstrates the controlled release path.

This is a learning simulation. The approval option is not secure authentication and does not replace GitHub or GitLab pull-request reviews and server-enforced branch permissions.

## 9. Assumptions

The supplied sample data was used to infer the following validation rules because the data dictionary does not specify all allowed values:

- Allowed stages: received, processing, shipped, complete.
- Allowed statuses: pending, open, closed.
- Duration must be a positive integer.
- Run IDs must be unique.
- Version format: Version 1 through Version 5.

These are project assumptions, not confirmed official business rules.

## 10. Limitations

- Uses synthetic sample data only.
- Validation is implemented as a local Python script.
- No cloud deployment is configured.
- No automated CI/CD service is connected.
- Branch protection is demonstrated using a local Git hook.
- Approval is simulated and is not production-grade authentication.

## 11. Security

No real customer information, passwords, API keys, or production credentials are included.

## 12. Release Information

Release: v1.0

Release branch: release/v1.0

Production branch: main

Release commit: 84b097c
