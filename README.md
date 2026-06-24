
# okta-iam-automation

Okta IAM Automation Project

A hands-on identity and access management (IAM) project built using Okta, demonstrating core enterprise identity concepts including SSO, MFA, RBAC, and API-driven automation.

What This Project Covers


User Lifecycle Management — Programmatic user provisioning and deactivation via Okta's REST API
Single Sign-On (SSO) — OIDC-based web application configured with group-scoped access
Role-Based Access Control (RBAC) — Group-based access assignment instead of individual permissions
Multi-Factor Authentication (MFA) — Authentication policy requiring password plus an additional factor, including phishing-resistant possession factor constraints
API Automation (Python) — Scripts that interact directly with the Okta Management API to automate identity operations
Bulk Provisioning — CSV-based bulk user creation, simulating real HR onboarding workflows


Tech Stack


Okta (Identity Provider)
Python (requests, python-dotenv, csv)
REST APIs
Git/GitHub


Project Structure

okta-automation/


user.py - Main automation script
users.csv - Sample bulk-import data
.gitignore - Excludes secrets.env from version control
README.md - This file


Script Functions

FunctionPurposecreate_user()Creates a single user via Okta APIbulk_create_users()Reads a CSV file and provisions multiple users in one runadd_user_to_group()Assigns a user to a group, granting role-based app accessdeactivate_user()Deactivates a user, simulating employee offboarding

Why This Project Matters

In real organizations, manually provisioning and deprovisioning users for every application is slow and error-prone. This project demonstrates how identity lifecycle tasks — onboarding, access assignment, and offboarding — can be automated using Okta's REST API, reducing manual operational work and improving consistency. This mirrors real-world Joiner-Mover-Leaver (JML) automation used in enterprise IAM platforms.

Security Notes


API credentials are stored in a secrets.env file, excluded from version control via .gitignore
Authentication uses Okta's SSWS token scheme, passed via the Authorization header
This is a learning/demo project built on a free Okta Developer trial org; it does not contain real production data


Setup (To Run Locally)

Install dependencies:

pip install requests python-dotenv

Create a secrets.env file with:

OKTA_DOMAIN=https://your-okta-domain.okta.com
OKTA_API_TOKEN=your_api_token_here

Run the script:

python user.pyHands-on Okta IAM project - SSO, MFA, RBAC, and Python automation
