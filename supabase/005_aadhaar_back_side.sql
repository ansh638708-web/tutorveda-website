-- =====================================================================
-- Tutorveda: migration 005 — Aadhaar back side.
-- When a tutor chooses Aadhaar card as ID proof they upload the front
-- (id_doc_path) and the back (id_doc_back_path). Other IDs use one file.
-- Run once in Supabase > SQL Editor. Safe to run again.
-- =====================================================================
alter table public.tutors add column if not exists id_doc_back_path text check (char_length(id_doc_back_path) <= 300);

select 'Aadhaar back side column ready' as result;
