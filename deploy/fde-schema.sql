-- Administrator-managed qualification and customer project assignment.
CREATE TABLE IF NOT EXISTS aent_fde_qualifications (
 subject text NOT NULL, domain text NOT NULL CHECK(domain='enterprise'),
 criteria text[] NOT NULL CHECK(cardinality(criteria)>0),
 status text NOT NULL CHECK(status IN ('ACTIVE','SUSPENDED','REVOKED')),
 expires_at timestamptz NOT NULL, reference text NOT NULL,
 PRIMARY KEY(subject,domain)
);
CREATE TABLE IF NOT EXISTS aent_fde_assignments (
 project_id uuid NOT NULL REFERENCES aent_enterprise_projects(id),
 subject text NOT NULL, scope text[] NOT NULL CHECK(cardinality(scope)>0),
 expires_at timestamptz NOT NULL, revoked boolean NOT NULL DEFAULT false,
 owner_subject text NOT NULL CHECK(owner_subject<>subject), reference text NOT NULL,
 PRIMARY KEY(project_id,subject)
);
REVOKE ALL PRIVILEGES ON aent_fde_qualifications,aent_fde_assignments FROM aent_runtime;
GRANT SELECT ON aent_fde_qualifications,aent_fde_assignments TO aent_runtime;
