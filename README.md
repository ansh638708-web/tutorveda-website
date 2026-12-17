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

## Photo credits
Free photos from Unsplash, used under the [Unsplash License](https://unsplash.com/license):
- `images/parents.jpg`: sofatutor, https://unsplash.com/photos/zgq9OXecyqI
- `images/tutors.jpg`: Sanket Mishra, https://unsplash.com/photos/r11DL_vyJ7I
- `images/institutes.jpg`: Faisal Qureshi, https://unsplash.com/photos/rwmYLRgkjsE
