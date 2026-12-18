# Tutor Veda website + CRM

Static site (no build step) backed by Supabase.

| File | What it is |
|---|---|
| `index.html` | Public website. Demo form and tutor finder save leads; shows approved tutors and open jobs. |
| `tutor.html` | Tutor portal: sign up / log in, fill profile, see review status. |
| `crm.html` | Admin CRM (only users listed in `public.admins`): leads, tutor approval, jobs. |
| `config.js` | Supabase URL, publishable key, WhatsApp number. |
| `supabase/schema.sql` | Tables, row level security and admin setup. Run once in Supabase SQL Editor. |

The publishable key is public by design. Never commit the Supabase secret / service_role key.

## Local preview
Open the folder with any static server, e.g. `npx serve .`, then visit `/`, `/tutor.html`, `/crm.html`.

## Photos
`images/parents.jpg`, `images/tutors.jpg` and `images/institutes.jpg` are AI-generated illustrations supplied by the owner. They show models, not real Tutor Veda staff or students.

`images/boards/*.png`: logos of CBSE, CISCE, UP Board (UPMSP), IB, Cambridge IGCSE and NIOS, supplied by the owner. They belong to those organisations and are shown only to indicate the syllabus taught.

Subject illustrations (`images/subjects/`) are AI-generated images supplied by the owner.
