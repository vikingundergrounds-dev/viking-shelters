create table if not exists public.designs (
  id uuid primary key,
  body jsonb not null,
  created_at timestamptz not null default now(),
  constraint designs_body_size check (octet_length(body::text) <= 100000)
);

alter table public.designs enable row level security;
revoke all on table public.designs from public, anon, authenticated;

create or replace function public.save_design(did uuid, payload jsonb)
returns uuid
language plpgsql
security definer
set search_path = public
as $$
begin
  if did is null or payload is null then
    raise exception 'missing design';
  end if;
  if octet_length(payload::text) > 100000 then
    raise exception 'design too large';
  end if;
  insert into public.designs (id, body) values (did, payload);
  return did;
end;
$$;

create or replace function public.get_design(did uuid)
returns jsonb
language sql
security definer
stable
set search_path = public
as $$
  select body from public.designs where id = did;
$$;

revoke all on function public.save_design(uuid, jsonb) from public;
revoke all on function public.get_design(uuid) from public;
grant execute on function public.save_design(uuid, jsonb) to anon, authenticated;
grant execute on function public.get_design(uuid) to anon, authenticated;
