// Tutor Veda site settings.
// The publishable key is meant to be public; data is protected by the
// row level security rules in supabase/schema.sql. Never put the secret key here.
window.TV = {
  url: 'https://pcjzrdswqwozirmgmtpb.supabase.co',
  key: 'sb_publishable_xb7Wbpap7VxjqejC8pH9nA_VZOTefBd',
  whatsapp: '918808902496'
};
window.TV.db = (window.supabase && window.supabase.createClient)
  ? window.supabase.createClient(window.TV.url, window.TV.key)
  : null;
