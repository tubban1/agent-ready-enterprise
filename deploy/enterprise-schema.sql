-- Apply with the DB owner; runtime cannot enroll members or activate authorizations.
CREATE TABLE IF NOT EXISTS aent_enterprise_members (
 tenant uuid NOT NULL, subject text NOT NULL, role text NOT NULL CHECK(role IN ('OWNER','IMPLEMENTER','REVIEWER')),
 PRIMARY KEY (tenant,subject)
);
CREATE TABLE IF NOT EXISTS aent_enterprise_projects (
 id uuid PRIMARY KEY DEFAULT gen_random_uuid(), tenant uuid NOT NULL,
 title text NOT NULL CHECK(length(title) BETWEEN 1 AND 100), revision integer NOT NULL DEFAULT 0,
 state jsonb NOT NULL, created_at timestamptz DEFAULT now()
);
CREATE TABLE IF NOT EXISTS aent_enterprise_authorizations (
 project_id uuid PRIMARY KEY REFERENCES aent_enterprise_projects(id), reference text NOT NULL,
 scope text[] NOT NULL CHECK(cardinality(scope)>0), expires_at timestamptz NOT NULL, revoked boolean NOT NULL DEFAULT false,
 owner_subject text NOT NULL, reviewer_subject text NOT NULL CHECK(owner_subject<>reviewer_subject)
);
CREATE TABLE IF NOT EXISTS aent_enterprise_events (
 id uuid PRIMARY KEY DEFAULT gen_random_uuid(), project_id uuid NOT NULL REFERENCES aent_enterprise_projects(id),
 revision integer NOT NULL, subject text NOT NULL, operation text NOT NULL, created_at timestamptz DEFAULT now(),
 UNIQUE(project_id,revision)
);
-- Neon default privileges can grant CRUD on newly created tables; narrow explicitly.
REVOKE ALL PRIVILEGES ON aent_enterprise_members,aent_enterprise_authorizations,aent_enterprise_events,aent_enterprise_projects FROM aent_runtime;
GRANT SELECT ON aent_enterprise_members,aent_enterprise_authorizations TO aent_runtime;
GRANT SELECT,INSERT ON aent_enterprise_projects TO aent_runtime;
GRANT UPDATE(revision,state) ON aent_enterprise_projects TO aent_runtime;
GRANT SELECT,INSERT ON aent_enterprise_events TO aent_runtime;
