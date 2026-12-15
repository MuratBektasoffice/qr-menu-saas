-- Supabase > SQL Editor'da bir kez çalıştırın.
create or replace function public.create_order(p_business_id uuid, p_table_id uuid, p_items jsonb)
returns uuid
language plpgsql
security definer
set search_path = public
as $$
declare
  v_order_id uuid;
  v_total numeric;
  v_count int;
begin
  if p_items is null or jsonb_array_length(p_items) = 0 then
    raise exception 'empty_cart';
  end if;

  with req as (
    select (e->>'menu_item_id')::uuid as menu_item_id, sum((e->>'quantity')::int) as quantity
    from jsonb_array_elements(p_items) e
    group by 1
  )
  select count(*), coalesce(sum(m.price * r.quantity), 0)
  into v_count, v_total
  from req r
  join menu_items m on m.id = r.menu_item_id
   and m.business_id = p_business_id
   and m.is_available = true
  where r.quantity > 0;

  if v_count <> (select count(distinct (e->>'menu_item_id')) from jsonb_array_elements(p_items) e) then
    raise exception 'invalid_items';
  end if;

  insert into orders (business_id, table_id, status, total_amount)
  values (p_business_id, p_table_id, 'pending', v_total)
  returning id into v_order_id;

  insert into order_items (order_id, menu_item_id, quantity, unit_price, status)
  select v_order_id, m.id, r.quantity, m.price, 'pending'
  from (
    select (e->>'menu_item_id')::uuid as menu_item_id, sum((e->>'quantity')::int) as quantity
    from jsonb_array_elements(p_items) e group by 1
  ) r
  join menu_items m on m.id = r.menu_item_id;

  return v_order_id;
end;
$$;

grant execute on function public.create_order(uuid, uuid, jsonb) to anon, authenticated;
