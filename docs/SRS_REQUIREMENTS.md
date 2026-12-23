# CRM System — Requirements Baseline

This document records the expanded functional and non-functional requirements supplied for the CRM project.

## 1. Functional requirements

| ID | Requirement |
|---|---|
| FR-01 | The system shall allow registered users to log in using valid credentials. |
| FR-02 | The system shall reject invalid login credentials and display an appropriate error message. |
| FR-03 | The system shall allow authorized users to log out securely. |
| FR-04 | The system shall restrict access to features according to the user's assigned role. |
| FR-05 | The administrator shall be able to create, update, deactivate, and manage user accounts. |
| FR-06 | The system shall allow authorized users to create customer records. |
| FR-07 | Each customer record shall contain a unique identifier and relevant information, such as name, contact details, company, and address. |
| FR-08 | The system shall allow authorized users to view and update customer information. |
| FR-09 | The system shall allow authorized users to delete or archive customer records according to the system's access rules. |
| FR-10 | The system shall prevent duplicate customer records based on configured identification criteria. |
| FR-11 | The system shall allow users to search and filter customers by name, email address, company, or other supported fields. |
| FR-12 | The system shall allow users to create and maintain lead records. |
| FR-13 | Each lead shall contain relevant information, including contact details, lead source, assigned representative, and status. |
| FR-14 | The system shall allow users to update lead status, such as New, Contacted, Qualified, Converted, or Lost. |
| FR-15 | The system shall allow qualified leads to be converted into customer records without unnecessary duplication. |
| FR-16 | The system shall allow sales representatives to record and update sales opportunities, including their estimated value and stage. |
| FR-17 | The system shall allow users to record customer interactions, including calls, meetings, emails, and notes. |
| FR-18 | Each interaction record shall be associated with the relevant customer or lead. |
| FR-19 | The system shall display the chronological interaction history of a customer or lead. |
| FR-20 | The system shall record the date, type, and description of each interaction. |
| FR-21 | The system shall allow users to create follow-up tasks linked to customers, leads, or sales opportunities. |
| FR-22 | Each task shall contain a description, due date, priority, assigned user, and status. |
| FR-23 | The system shall allow users to update task status to Pending, In Progress, or Completed. |
| FR-24 | The system shall display upcoming and overdue tasks. |
| FR-25 | The system may provide notifications or reminders for upcoming follow-up activities. |
| FR-26 | The system shall generate reports on customer records, lead status, and sales opportunities. |
| FR-27 | The system shall allow users with appropriate permissions to view sales performance summaries. |
| FR-28 | Reports shall support filtering by date range, status, or assigned representative where applicable. |
| FR-29 | The system shall present report results in a readable format. |
| FR-30 | The system may support exporting reports to CSV or PDF format. |
| FR-31 | The system shall store customer, lead, interaction, task, and sales opportunity records in a structured database. |
| FR-32 | The system shall validate mandatory fields before saving records. |
| FR-33 | The system shall display meaningful error messages when an operation fails. |
| FR-34 | The system shall maintain appropriate audit records for significant changes to data and user access, where required. |
| FR-35 | The system shall support database backup and recovery procedures. |

## 2. Non-functional requirements

| ID | Requirement |
|---|---|
| NFR-01 | Under normal operating conditions, common operations such as opening a customer record or performing a search should complete within three seconds. |
| NFR-02 | The system should support at least 100 concurrent users under the intended deployment configuration. |
| NFR-03 | The system shall process data operations without unnecessary duplication or loss of records. |
| NFR-04 | The system shall require authentication before granting access to protected functions. |
| NFR-05 | The system shall enforce role-based authorization for restricted operations. |
| NFR-06 | The system shall protect data transmitted over the network using HTTPS. |
| NFR-07 | The system shall validate user input to reduce the risk of common application attacks. |
| NFR-08 | Passwords, if managed locally, shall be stored using an appropriate password-hashing algorithm rather than as plaintext. |
| NFR-09 | The system shall prevent unauthorized access to customer records and administrative functions. |
| NFR-10 | The system shall preserve data consistency when creating, updating, or deleting records. |
| NFR-11 | The system shall provide clear error messages when operations cannot be completed. |
| NFR-12 | The system shall support recovery of backed-up data following a failure. |
| NFR-13 | The system should target 99% monthly availability, excluding planned maintenance, subject to the hosting environment. |
| NFR-14 | The interface shall use consistent navigation, labels, and layouts. |
| NFR-15 | Users shall be able to perform common operations without specialized technical training. |
| NFR-16 | The system shall provide understandable validation messages and instructions. |
| NFR-17 | The interface should follow basic accessibility practices, including readable text and keyboard-accessible controls. |
| NFR-18 | The software shall be organized into modular components. |
| NFR-19 | The system shall maintain appropriate technical documentation. |
| NFR-20 | The codebase shall follow consistent coding conventions to simplify maintenance and debugging. |
| NFR-21 | The system architecture should allow the database and application server resources to be upgraded as usage increases. |
| NFR-22 | The system should support an increase in customer records and user accounts without requiring a complete redesign. |
| NFR-23 | The system shall support current versions of major web browsers, including Chrome, Firefox, Edge, and Safari. |
| NFR-24 | The application should be deployable on compatible cloud or on-premises infrastructure with minimal configuration changes. |
| NFR-25 | The system shall enforce data validation and database constraints to preserve record integrity. |
| NFR-26 | The system shall restrict access to personal and business information to authorized users. |

## 3. Requirement interpretation

- "Shall" denotes a mandatory requirement.
- "Should" denotes a target or recommended quality attribute.
- "May" denotes an optional capability.
- A requirement is not considered implemented merely because it is documented.
- Implementation status and test evidence are recorded separately in `REQUIREMENTS_TRACEABILITY.md`.
