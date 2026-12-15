# QR Menü & Canlı Sipariş (Supabase)

## Problem
Çok işletmeli QR menü: `?b=business_id&t=table_id`, Supabase'den kategori/ürün çek, sepet çekmecesi, "Siparişi Onayla" → orders + order_items, sipariş numarası ve "mutfağa iletildi" ekranı.

## Mimari
React frontend + Supabase JS (BaaS). Sipariş kaydı tek adımda `create_order` RPC (/app/supabase/create_order.sql) ile yapılır; fiyat/toplam sunucuda menu_items'tan hesaplanır.

## Şema
categories(id, business_id, name, sort_order) · menu_items(id, business_id, category_id, name, description, price, is_available) · orders(id, business_id, table_id, status, total_amount, created_at) · order_items(id, order_id, menu_item_id, quantity, unit_price, status, created_at)

## Yapılanlar
- 2026-12: Mobil menü, kategori filtresi, sepet çekmecesi, başarı ekranı
- 2026-12: Gerçek şemaya eşleme, demo veriler kaldırıldı (hata mesajı gösteriliyor), RPC ile atomik sipariş

## Engelli / Backlog
- P0: Supabase proje adresi (rctcelvuiirtmpgbumcf.supabase.co) DNS'te çözülmüyor — proje duraklatılmış/silinmiş olabilir
- P0: create_order.sql Supabase'de çalıştırılmalı; RLS'de anon için categories/menu_items SELECT izni
- P1: Mutfak ekranı (canlı sipariş listesi), işletme adı gösterimi
