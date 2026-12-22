CREATE TABLE IF NOT EXISTS aent_trial_grants (
 token_hash text PRIMARY KEY CHECK (token_hash ~ '^[a-f0-9]{64}$'),
 participant text NOT NULL CHECK (length(participant) BETWEEN 1 AND 64),
 expires_at timestamptz NOT NULL,
 revoked boolean NOT NULL DEFAULT false
);
CREATE TABLE IF NOT EXISTS aent_trials (
 id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
 token_hash text NOT NULL REFERENCES aent_trial_grants(token_hash),
 case_id text NOT NULL,
 revision integer NOT NULL DEFAULT 0 CHECK (revision BETWEEN 0 AND 21),
 history jsonb NOT NULL DEFAULT '[]'::jsonb,
 final_result jsonb,
 created_at timestamptz NOT NULL DEFAULT now(),
 updated_at timestamptz NOT NULL DEFAULT now(),
 UNIQUE(token_hash,case_id)
);
