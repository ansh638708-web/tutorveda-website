-- =====================================================================
-- Tutorveda: parent reviews (run once in Supabase > SQL Editor)
-- Parents submit a review on the website -> it lands as 'pending'.
-- The admin approves it in the CRM -> it shows on the website.
-- The phone number is never shown publicly (public reads go through
-- the get_reviews() function, which returns only safe columns).
-- =====================================================================

create table if not exists public.reviews (
  id         bigint generated always as identity primary key,
  created_at timestamptz not null default now(),
  name       text not null check (char_length(btrim(name)) between 2 and 60),
  area       text check (char_length(area) <= 80),
  phone      text check (phone ~ '^[6-9][0-9]{9}$'),
  rating     smallint not null check (rating between 1 and 5),
  review     text not null check (char_length(btrim(review)) between 10 and 600),
  status     text not null default 'pending' check (status in ('pending','approved','hidden'))
);
alter table public.reviews enable row level security;

drop policy if exists "anyone submits a review" on public.reviews;
create policy "anyone submits a review" on public.reviews
  for insert to anon, authenticated
  with check (status = 'pending');

drop policy if exists "admin reads reviews" on public.reviews;
create policy "admin reads reviews" on public.reviews
  for select to authenticated using (public.is_admin());

drop policy if exists "admin updates reviews" on public.reviews;
create policy "admin updates reviews" on public.reviews
  for update to authenticated using (public.is_admin()) with check (public.is_admin());

drop policy if exists "admin deletes reviews" on public.reviews;
create policy "admin deletes reviews" on public.reviews
  for delete to authenticated using (public.is_admin());

grant insert on public.reviews to anon, authenticated;
grant select, update, delete on public.reviews to authenticated;

-- public list of approved reviews (no phone numbers), page by page
drop function if exists public.get_reviews();
create or replace function public.get_reviews(p_offset int default 0, p_limit int default 6)
returns table (id bigint, created_at timestamptz, name text, area text, rating smallint, review text)
language sql stable security definer set search_path = public as $$
  select r.id, r.created_at, r.name, r.area, r.rating, r.review
  from public.reviews r
  where r.status = 'approved'
  order by r.created_at desc, r.id desc
  offset greatest(coalesce(p_offset, 0), 0)
  limit least(greatest(coalesce(p_limit, 6), 1), 50);
$$;
revoke all on function public.get_reviews(int, int) from public;
grant execute on function public.get_reviews(int, int) to anon, authenticated;

-- total count and average of ALL approved reviews
create or replace function public.review_stats()
returns table (total bigint, average numeric)
language sql stable security definer set search_path = public as $$
  select count(*), round(avg(rating)::numeric, 1)
  from public.reviews
  where status = 'approved';
$$;
revoke all on function public.review_stats() from public;
grant execute on function public.review_stats() to anon, authenticated;

select 'Reviews table ready' as result;
