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

Subject photos (`images/subjects/`), free under the [Unsplash License](https://unsplash.com/license):
- mathematics.jpg: Vitaly Gariev, https://unsplash.com/photos/0uKaXrG9zaQ
- physics.jpg: engin akyurt, https://unsplash.com/photos/KUeJcc4YUug
- chemistry.jpg: Alex Kondratiev, https://unsplash.com/photos/yS3XM9qx3hQ
- biology.jpg: Logan Gutierrez, https://unsplash.com/photos/Rl9bIWKCVF0
- english.jpg: Thorium, https://unsplash.com/photos/CfhVOs87bmk
- hindi.jpg: Rohan Solankurkar, https://unsplash.com/photos/0Sx2cziJnRM
