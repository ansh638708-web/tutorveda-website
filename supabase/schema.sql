-- =====================================================================
-- Tutor Veda: database setup (run once in Supabase > SQL Editor)
-- Tables: admins, leads, tutors, jobs  + view public_tutors
-- Before running: create the admin user in Authentication > Users
-- (email tutorveda41@gmail.com, "Auto Confirm User" ticked).
-- =====================================================================

-- ---------- admins ----------
create table if not exists public.admins (
  user_id uuid primary key references auth.users(id) on delete cascade
);
alter table public.admins enable row level security;

create or replace function public.is_admin()
returns boolean language sql stable security definer set search_path = public as $$
  select exists (select 1 from public.admins where user_id = auth.uid());
$$;
revoke all on function public.is_admin() from public;
grant execute on function public.is_admin() to anon, authenticated;

drop policy if exists "admin reads own row" on public.admins;
create policy "admin reads own row" on public.admins
  for select to authenticated using (user_id = auth.uid());
grant select on public.admins to authenticated;

-- ---------- shared trigger ----------
create or replace function public.touch_updated_at()
returns trigger language plpgsql as $$
begin
  new.updated_at := now();
  return new;
end $$;

-- ---------- leads (parent enquiries) ----------
create table if not exists public.leads (
  id         bigint generated always as identity primary key,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now(),
  source     text not null default 'demo' check (source in ('demo','finder','other')),
  name       text check (char_length(name) <= 100),
  phone      text not null check (phone ~ '^[6-9][0-9]{9}$'),
  class      text check (char_length(class) <= 60),
  subject    text check (char_length(subject) <= 60),
  board      text check (char_length(board) <= 60),
  mode       text check (char_length(mode) <= 40),
  area       text check (char_length(area) <= 150),
  gender     text check (char_length(gender) <= 20),
  status     text not null default 'new'
             check (status in ('new','contacted','demo','converted','lost')),
  notes      text check (char_length(notes) <= 2000)
);
alter table public.leads enable row level security;

drop trigger if exists leads_touch on public.leads;
create trigger leads_touch before update on public.leads
  for each row execute function public.touch_updated_at();

drop policy if exists "anyone submits a lead" on public.leads;
create policy "anyone submits a lead" on public.leads
  for insert to anon, authenticated
  with check (status = 'new' and notes is null);

drop policy if exists "admin reads leads" on public.leads;
create policy "admin reads leads" on public.leads
  for select to authenticated using (public.is_admin());

drop policy if exists "admin updates leads" on public.leads;
create policy "admin updates leads" on public.leads
  for update to authenticated using (public.is_admin()) with check (public.is_admin());

drop policy if exists "admin deletes leads" on public.leads;
create policy "admin deletes leads" on public.leads
  for delete to authenticated using (public.is_admin());

grant insert on public.leads to anon, authenticated;
grant select, update, delete on public.leads to authenticated;

-- ---------- tutors (one profile per signed-up tutor) ----------
create table if not exists public.tutors (
  id            uuid primary key references auth.users(id) on delete cascade,
  created_at    timestamptz not null default now(),
  updated_at    timestamptz not null default now(),
  full_name     text not null check (char_length(full_name) between 2 and 100),
  phone         text not null check (phone ~ '^[6-9][0-9]{9}$'),
  email         text check (char_length(email) <= 150),
  gender        text check (gender in ('Male','Female','Other')),
  qualification text not null check (char_length(qualification) <= 150),
  experience    int  check (experience between 0 and 60),
  subjects      text[] not null default '{}',
  classes       text check (char_length(classes) <= 150),
  boards        text[] not null default '{}',
  mode          text check (mode in ('Home','Online','Home & Online')),
  area          text check (char_length(area) <= 150),
  city          text check (char_length(city) <= 80),
  fee           int  check (fee between 0 and 200000),
  about         text check (char_length(about) <= 1000),
  status        text not null default 'pending'
                check (status in ('pending','approved','rejected')),
  admin_notes   text check (char_length(admin_notes) <= 2000)
);
alter table public.tutors enable row level security;

-- Tutors cannot approve themselves: any change made by a non-admin
-- keeps admin notes and sends the profile back for review.
create or replace function public.tutors_guard()
returns trigger language plpgsql security definer set search_path = public as $$
begin
  new.updated_at := now();
  if not public.is_admin() then
    if tg_op = 'INSERT' then
      new.status := 'pending';
      new.admin_notes := null;
    else
      new.id := old.id;
      new.created_at := old.created_at;
      new.status := 'pending';
      new.admin_notes := old.admin_notes;
    end if;
  end if;
  return new;
end $$;

drop trigger if exists tutors_guard on public.tutors;
create trigger tutors_guard before insert or update on public.tutors
  for each row execute function public.tutors_guard();

drop policy if exists "tutor creates own profile" on public.tutors;
create policy "tutor creates own profile" on public.tutors
  for insert to authenticated with check (id = auth.uid());

drop policy if exists "tutor or admin reads" on public.tutors;
create policy "tutor or admin reads" on public.tutors
  for select to authenticated using (id = auth.uid() or public.is_admin());

drop policy if exists "tutor or admin updates" on public.tutors;
create policy "tutor or admin updates" on public.tutors
  for update to authenticated
  using (id = auth.uid() or public.is_admin())
  with check (id = auth.uid() or public.is_admin());

drop policy if exists "admin deletes tutors" on public.tutors;
create policy "admin deletes tutors" on public.tutors
  for delete to authenticated using (public.is_admin());

grant select, insert, update, delete on public.tutors to authenticated;

-- Public, approved-only list for the website (no phone or email).
create or replace view public.public_tutors as
  select id, full_name, gender, qualification, experience, subjects, classes,
         boards, mode, area, city, fee
  from public.tutors
  where status = 'approved';
grant select on public.public_tutors to anon, authenticated;

-- ---------- jobs (tuition requirements shown to tutors) ----------
create table if not exists public.jobs (
  id         bigint generated always as identity primary key,
  created_at timestamptz not null default now(),
  title      text not null check (char_length(title) <= 120),
  location   text check (char_length(location) <= 120),
  budget     text check (char_length(budget) <= 60),
  gender     text not null default 'Any' check (gender in ('Any','Male','Female')),
  mode       text not null default 'Home' check (mode in ('Home','Online','Home & Online')),
  status     text not null default 'open' check (status in ('open','closed'))
);
alter table public.jobs enable row level security;

drop policy if exists "everyone reads open jobs" on public.jobs;
create policy "everyone reads open jobs" on public.jobs
  for select to anon, authenticated using (status = 'open' or public.is_admin());

drop policy if exists "admin writes jobs" on public.jobs;
create policy "admin writes jobs" on public.jobs
  for all to authenticated using (public.is_admin()) with check (public.is_admin());

grant select on public.jobs to anon;
grant select, insert, update, delete on public.jobs to authenticated;

-- ---------- make tutorveda41@gmail.com the admin ----------
insert into public.admins (user_id)
  select id from auth.users where email = 'tutorveda41@gmail.com'
  on conflict do nothing;

select 'admin set up: ' || count(*) as result from public.admins;
