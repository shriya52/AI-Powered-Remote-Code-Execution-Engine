# Database Schema

## users

Stores platform users.

Columns:

* id (Primary Key)
* username
* email
* password_hash
* created_at

Relationship:

* One user can create many jobs.

---

## jobs

Stores code submissions.

Columns:

* id (Primary Key)
* user_id (Foreign Key → users.id)
* language
* source_code
* status
* created_at

Relationship:

* One job belongs to one user.
* One job creates one execution.

---

## executions

Stores execution metadata.

Columns:

* id (Primary Key)
* job_id (Foreign Key → jobs.id)
* container_id
* started_at
* finished_at
* duration_ms

Relationship:

* One execution belongs to one job.
* One execution may create many logs.
* One execution has one result.

---

## logs

Stores stdout/stderr output.

Columns:

* id (Primary Key)
* execution_id (Foreign Key → executions.id)
* log_type
* content
* created_at

Relationship:

* Many logs belong to one execution.

---

## results

Stores final execution result.

Columns:

* id (Primary Key)
* execution_id (Foreign Key → executions.id)
* exit_code
* status
* output
* error_message
* created_at

Relationship:

* One result belongs to one execution.

---

# Relationships

users
└── jobs
└── executions
├── logs
└── results


# Indexing Strategy

jobs.user_id
executions.job_id
logs.execution_id
results.execution_id