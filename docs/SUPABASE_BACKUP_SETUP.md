# Durable evidence-store backups (optional)

The scheduled workflow can persist its latest verified evidence-store archive in a **private Supabase Storage bucket**. Without these secrets, the workflow still runs and publishes a GitHub Actions artifact, but that artifact expires after 14 days and is not durable history.

## One-time setup

1. In Supabase, create a Storage bucket named for example `universe-evidence-backups`.
2. Keep the bucket **private**. Do not create public read access or a public bucket policy.
3. In the Supabase project settings, copy the project URL and the service-role key. The service-role key bypasses Row Level Security; treat it as a server secret.
4. In the GitHub repository, open **Settings → Secrets and variables → Actions → New repository secret** and add:
   - `SUPABASE_URL`: project URL, e.g. `https://your-project.supabase.co`
   - `SUPABASE_SERVICE_ROLE_KEY`: service-role secret
   - `SUPABASE_BACKUP_BUCKET`: exact private bucket name

Never commit these values, place them in source files, or expose the service-role key to browser/mobile clients.

## Workflow behavior

- At the start of each daily run, if all three secrets exist, the workflow downloads `evidence-store/latest.zip` from the private bucket and restores it using the backup module's archive integrity and path validation.
- A missing object on the first run is treated as an empty store, not as an error.
- After ingestion, the workflow creates a verified archive and uploads it to the same object path with upsert enabled.
- The normal GitHub Actions artifact is still published as a secondary 14-day copy.
- If the secrets are absent, the workflow explicitly reports that persistence is not configured and runs without cross-run continuity.
- A failed remote download, authentication error, invalid archive, or upload error fails the workflow rather than silently pretending persistence succeeded.

## Manual verification

The Python adapter has mocked tests only. The repository does not contain your Supabase credentials, and no real remote upload/download has been performed. After adding the three GitHub secrets, run **Actions → daily-world-intelligence-brief → Run workflow** and verify the workflow succeeds. Confirm the private bucket contains `evidence-store/latest.zip`.

The latest archive is overwritten each day. Supabase bucket versioning/retention is not assumed; configure provider-side backups separately if historical archive versions are required.
