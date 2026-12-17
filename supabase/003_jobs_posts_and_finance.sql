-- =====================================================================
-- Tutor Veda: migration 003 — richer tuition jobs (for WhatsApp posts
-- and the public job page) + revenue / expense ledger for the CRM.
-- Run once in Supabase > SQL Editor. Safe to run again.
-- =====================================================================

-- ---------- jobs: extra details ----------
alter table public.jobs add column if not exists address       text check (char_length(address) <= 200);
alter table public.jobs add column if not exists subjects      text check (char_length(subjects) <= 120);
alter table public.jobs add column if not exists days          text check (char_length(days) <= 60);
alter table public.jobs add column if not exists timing        text check (char_length(timing) <= 60);
alter table public.jobs add column if not exists map_url       text check (char_length(map_url) <= 400 and map_url ~* '^https?://');
alter table public.jobs add column if not exists contact_name  text check (char_length(contact_name) <= 60);
alter table public.jobs add column if not exists contact_phone text check (contact_phone ~ '^[6-9][0-9]{9}$');
alter table public.jobs add column if not exists urgent        boolean not null default false;

-- ---------- finance ledger (admin only) ----------
create table if not exists public.transactions (
  id         bigint generated always as identity primary key,
  created_at timestamptz not null default now(),
  entry_date date not null default current_date,
  kind       text not null check (kind in ('income','expense')),
  category   text not null check (char_length(category) between 1 and 60),
  amount     numeric(12,2) not null check (amount > 0 and amount < 100000000),
  note       text check (char_length(note) <= 300)
);
alter table public.transactions enable row level security;

drop policy if exists "admin manages transactions" on public.transactions;
create policy "admin manages transactions" on public.transactions
  for all to authenticated using (public.is_admin()) with check (public.is_admin());

grant select, insert, update, delete on public.transactions to authenticated;
revoke all on public.transactions from anon;

select 'migration 003 done' as result;
