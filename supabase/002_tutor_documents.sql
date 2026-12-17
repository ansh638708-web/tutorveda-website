-- =====================================================================
-- Tutor Veda: migration 002 — tutor photo, ID proof, marksheet, bio,
-- rejection reason. Run once in Supabase > SQL Editor (after schema.sql).
-- Safe to run again.
-- =====================================================================

-- ---------- new columns on tutors ----------
alter table public.tutors add column if not exists photo_path    text check (char_length(photo_path) <= 300);
alter table public.tutors add column if not exists id_type       text check (id_type in ('Aadhaar card','PAN card','Voter ID','Driving licence','Passport'));
alter table public.tutors add column if not exists id_doc_path   text check (char_length(id_doc_path) <= 300);
alter table public.tutors add column if not exists qual_doc_path text check (char_length(qual_doc_path) <= 300);
alter table public.tutors add column if not exists reject_reason text check (char_length(reject_reason) <= 500);
alter table public.tutors add column if not exists consent_at    timestamptz;

-- Tutors cannot approve themselves or change the admin's notes/reason.
create or replace function public.tutors_guard()
returns trigger language plpgsql security definer set search_path = public as $$
begin
  new.updated_at := now();
  if not public.is_admin() then
    if tg_op = 'INSERT' then
      new.status := 'pending';
      new.admin_notes := null;
      new.reject_reason := null;
    else
      new.id := old.id;
      new.created_at := old.created_at;
      new.status := 'pending';
      new.admin_notes := old.admin_notes;
      new.reject_reason := old.reject_reason;
    end if;
  end if;
  return new;
end $$;

-- Public list for the website now includes the photo and bio (still no phone, email or documents).
create or replace view public.public_tutors as
  select id, full_name, gender, qualification, experience, subjects, classes,
         boards, mode, area, city, fee, photo_path, about
  from public.tutors
  where status = 'approved';
grant select on public.public_tutors to anon, authenticated;

-- ---------- storage buckets ----------
-- Photos: public (shown on the website after approval). Max 2 MB, images only.
-- Documents: PRIVATE (only the tutor and the admin can open them). Max 5 MB.
insert into storage.buckets (id, name, public, file_size_limit, allowed_mime_types)
values
  ('tutor-photos', 'tutor-photos', true,  2097152, array['image/jpeg','image/png','image/webp']),
  ('tutor-docs',   'tutor-docs',   false, 5242880, array['image/jpeg','image/png','image/webp','application/pdf'])
on conflict (id) do update
  set public = excluded.public,
      file_size_limit = excluded.file_size_limit,
      allowed_mime_types = excluded.allowed_mime_types;

-- Each tutor may only touch files inside a folder named after their own user id.
drop policy if exists "tutor photos: own folder or admin" on storage.objects;
create policy "tutor photos: own folder or admin" on storage.objects
  for all to authenticated
  using      (bucket_id = 'tutor-photos' and ((storage.foldername(name))[1] = auth.uid()::text or public.is_admin()))
  with check (bucket_id = 'tutor-photos' and ((storage.foldername(name))[1] = auth.uid()::text or public.is_admin()));

drop policy if exists "tutor docs: own folder or admin" on storage.objects;
create policy "tutor docs: own folder or admin" on storage.objects
  for all to authenticated
  using      (bucket_id = 'tutor-docs' and ((storage.foldername(name))[1] = auth.uid()::text or public.is_admin()))
  with check (bucket_id = 'tutor-docs' and ((storage.foldername(name))[1] = auth.uid()::text or public.is_admin()));

select 'migration 002 done: ' || count(*) || ' buckets' as result
  from storage.buckets where id in ('tutor-photos','tutor-docs');
