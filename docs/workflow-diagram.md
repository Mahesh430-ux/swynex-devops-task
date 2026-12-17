# SWYNEX DevOps Workflow

## Workflow

Synthetic Input Data
        |
        v
Original CSV / JSON
        |
        v
Feature Branch
        |
        v
Python CSV Validation
        |
        v
Validation Tests
   /     |      \
Normal  Empty  Invalid
   \     |      /
        v
Evidence Logs
        |
        v
Merge into Develop
        |
        v
Release Branch v1.0
        |
        v
Final Validation
        |
        v
Protected Main Branch
        |
        v
Git Tag v1.0

## Branch Strategy

- main: Final release branch.
- develop: Integration branch.
- feature/data-validation: Feature development.
- release/v1.0: Release preparation.

## Protection Mechanism

A Git pre-receive hook rejects unapproved pushes to main and release branches.

An approval push option simulates an approved update.
