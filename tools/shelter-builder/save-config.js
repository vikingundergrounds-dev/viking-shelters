/**
 * Saved designs and the real-quote button.
 *
 * Both features work with these fields empty.
 * Save falls back to a private link that contains the design.
 * Request a real quote stays off and does not email or submit anything.
 *
 * NEVER put a Supabase service_role key here. That key bypasses row security.
 * The anon key is a public client key. It is safe to commit only after the
 * SQL in supabase/designs.sql is applied, because that SQL does not allow
 * listing designs. Until you are ready, leave both Supabase fields blank.
 *
 * Owner setup (optional database):
 * 1. Create a free project at https://supabase.com
 * 2. SQL editor → run tools/shelter-builder/supabase/designs.sql
 * 3. Project Settings → API → copy the Project URL and the anon public key
 * 4. Paste them below. Do not paste the service_role key.
 *
 * Owner setup (optional quote destination):
 * Set quoteRequestUrl to an https endpoint you control.
 * Leave it blank until that exists. mailto: and http: are ignored.
 */
window.VS_SAVE = {
  supabaseUrl: "",
  supabaseAnonKey: "",
  quoteRequestUrl: ""
};
