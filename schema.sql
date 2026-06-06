CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    username VARCHAR(100) NOT NULL UNIQUE,
    email VARCHAR(255) NOT NULL UNIQUE,
    password_hash TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE jobs (
    id SERIAL PRIMARY KEY,
    user_id INTEGER NOT NULL,
    language VARCHAR(50) NOT NULL,
    source_code TEXT NOT NULL,
    status VARCHAR(50) DEFAULT 'pending',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_jobs_user
        FOREIGN KEY (user_id)
        REFERENCES users(id)
        ON DELETE CASCADE
);

CREATE TABLE executions (
    id SERIAL PRIMARY KEY,
    job_id INTEGER NOT NULL,
    container_id VARCHAR(255),
    started_at TIMESTAMP,
    finished_at TIMESTAMP,
    duration_ms INTEGER,

    CONSTRAINT fk_executions_job
        FOREIGN KEY (job_id)
        REFERENCES jobs(id)
        ON DELETE CASCADE
);

CREATE TABLE logs (
    id SERIAL PRIMARY KEY,
    execution_id INTEGER NOT NULL,
    log_type VARCHAR(20) NOT NULL,
    content TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_logs_execution
        FOREIGN KEY (execution_id)
        REFERENCES executions(id)
        ON DELETE CASCADE
);

CREATE TABLE results (
    id SERIAL PRIMARY KEY,
    execution_id INTEGER NOT NULL UNIQUE,
    exit_code INTEGER,
    status VARCHAR(50),
    output TEXT,
    error_message TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_results_execution
        FOREIGN KEY (execution_id)
        REFERENCES executions(id)
        ON DELETE CASCADE
);
CREATE INDEX idx_jobs_user_id
ON jobs(user_id);

CREATE INDEX idx_executions_job_id
ON executions(job_id);

CREATE INDEX idx_logs_execution_id
ON logs(execution_id);

CREATE INDEX idx_results_execution_id
ON results(execution_id);