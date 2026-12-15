import { useEffect, useMemo, useState } from "react";
import { Check, ChevronUp, Minus, Plus, Utensils, X } from "lucide-react";
import { supabase } from "@/lib/supabaseClient";
import "@/App.css";

const money = (value) => `${Number(value || 0).toLocaleString("tr-TR")} ₺`;
const itemName = (item) => item.name || item.title || item.product_name || "Ürün";
const itemImage = (item) => item.image_url || item.image || item.photo_url;

function readContext() { const params = new URLSearchParams(window.location.search); return { businessId: params.get("b"), tableId: params.get("t") }; }

export default function App() {
  const [{ businessId, tableId }] = useState(readContext);
  const [menu, setMenu] = useState([]); const [categories, setCategories] = useState([]); const [activeCategory, setActiveCategory] = useState("all");
  const [cart, setCart] = useState([]); const [cartOpen, setCartOpen] = useState(false); const [loading, setLoading] = useState(true); const [error, setError] = useState(""); const [order, setOrder] = useState(null); const [submitting, setSubmitting] = useState(false);

  useEffect(() => {
    async function loadMenu() {
      setLoading(true);
      if (!businessId) { setError("Geçersiz QR kod. Lütfen masadaki QR kodu tekrar okutun."); setLoading(false); return; }
      try {
        const query = Promise.all([
          supabase.from("categories").select("id, name, sort_order").eq("business_id", businessId).order("sort_order", { ascending: true }),
          supabase.from("menu_items").select("id, category_id, name, description, price").eq("business_id", businessId).eq("is_available", true).order("name", { ascending: true }),
        ]);
        const timeout = new Promise((_, reject) => setTimeout(() => reject(new Error("timeout")), 6000));
        const [categoryResult, itemResult] = await Promise.race([query, timeout]);
        if (categoryResult.error || itemResult.error) throw new Error("supabase-query-failed");
        setCategories([{ id: "all", name: "Hepsi" }, ...(categoryResult.data || [])]); setMenu(itemResult.data || []);
      } catch (queryError) {
        console.warn("Supabase menu loading failed:", queryError);
        setError("Menü yüklenemedi. Lütfen bağlantınızı kontrol edip sayfayı yenileyin.");
      }
      setLoading(false);
    }
    loadMenu();
  }, [businessId]);

  const visibleMenu = useMemo(() => activeCategory === "all" ? menu : menu.filter((item) => item.category_id === activeCategory || item.categoryId === activeCategory), [activeCategory, menu]);
  const totalItems = cart.reduce((sum, item) => sum + item.quantity, 0); const totalPrice = cart.reduce((sum, item) => sum + Number(item.price || 0) * item.quantity, 0);
  const addToCart = (item) => setCart((current) => { const found = current.find((entry) => entry.id === item.id); return found ? current.map((entry) => entry.id === item.id ? { ...entry, quantity: entry.quantity + 1 } : entry) : [...current, { ...item, quantity: 1 }]; });
  const changeQuantity = (id, delta) => setCart((current) => current.map((item) => item.id === id ? { ...item, quantity: item.quantity + delta } : item).filter((item) => item.quantity > 0));
  const submitOrder = async () => {
    if (!cart.length || !businessId || !tableId) return; setSubmitting(true); setError("");
    try {
      const { data: orderId, error: rpcError } = await supabase.rpc("create_order", { p_business_id: businessId, p_table_id: tableId, p_items: cart.map((item) => ({ menu_item_id: item.id, quantity: item.quantity })) });
      if (rpcError) throw rpcError;
      setOrder({ id: orderId }); setCart([]); setCartOpen(false);
    } catch (submitError) {
      console.warn("Supabase order submission failed:", submitError);
      setError("Sipariş gönderilemedi. Lütfen bağlantınızı kontrol edip tekrar deneyin.");
    } finally { setSubmitting(false); }
  };

  if (order) return <main className="success-screen" data-testid="order-success-screen"><div className="success-mark"><Check size={28} /></div><p className="eyebrow" data-testid="order-status-label">MUTFAĞA İLETİLDİ</p><h1 data-testid="order-success-title">Siparişiniz alındı</h1><p className="success-copy" data-testid="order-success-message">Ekibimiz siparişinizi hazırlamaya başladı.</p><div className="order-number" data-testid="order-number">#{String(order.id).slice(0, 8).toUpperCase()}</div><button className="primary-button" data-testid="new-order-button" onClick={() => setOrder(null)}>Yeni sipariş ver</button></main>;
  return <div className="app-shell">
    <header className="menu-header"><div className="brand-lockup"><span className="brand-icon"><Utensils size={18} /></span><div><p className="eyebrow" data-testid="venue-eyebrow">BUGÜNÜN MENÜSÜ</p><h1 data-testid="menu-title">Afiyetle.</h1></div></div><div className="table-chip" data-testid="table-context"><span>Masa</span><strong>{tableId ? String(tableId).slice(0, 4).toUpperCase() : "-"}</strong></div></header>
    {error && <div className="error-banner" data-testid="menu-error">{error}</div>}
    <section className="welcome-band"><div><p className="eyebrow" data-testid="welcome-eyebrow">HOŞ GELDİNİZ</p><h2 data-testid="welcome-title">Bir şeyler<br /><em>güzel</em> seçin.</h2></div><span className="leaf-mark">✦</span></section>
    <nav className="category-nav" aria-label="Kategoriler" data-testid="category-navigation">{categories.map((category) => <button key={category.id} className={activeCategory === category.id ? "category-button active" : "category-button"} data-testid={`category-${category.id}`} onClick={() => setActiveCategory(category.id)}>{category.name}</button>)}</nav>
    <main className="menu-content">{loading ? <div className="loading-state" data-testid="menu-loading">Menünüz hazırlanıyor…</div> : visibleMenu.length ? <div className="menu-grid">{visibleMenu.map((item) => <article className="menu-item" key={item.id} data-testid={`menu-item-${item.id}`}><div className="item-copy"><span className="item-category">{categories.find((category) => category.id === item.category_id)?.name || "SEÇİM"}</span><h3 data-testid={`menu-item-name-${item.id}`}>{itemName(item)}</h3><p data-testid={`menu-item-description-${item.id}`}>{item.description || "Günün taze ve özenli seçimi."}</p><strong data-testid={`menu-item-price-${item.id}`}>{money(item.price)}</strong><button className="add-button" data-testid={`add-to-cart-${item.id}`} onClick={() => addToCart(item)}><Plus size={17} /> Ekle</button></div>{itemImage(item) && <img src={itemImage(item)} alt={itemName(item)} data-testid={`menu-item-image-${item.id}`} />}</article>)}</div> : <div className="empty-state" data-testid="empty-menu">Bu kategoride henüz ürün yok.</div>}</main>
    {totalItems > 0 && <><button className="cart-bar" data-testid="cart-summary-button" onClick={() => setCartOpen(true)}><span className="cart-count">{totalItems}</span><span><small>SEPETİNİZ</small><strong>{money(totalPrice)}</strong></span><span className="cart-open-label">Detayları gör <ChevronUp size={17} /></span></button>{cartOpen && <div className="cart-overlay" data-testid="cart-overlay" onClick={() => setCartOpen(false)}><section className="cart-drawer" data-testid="cart-drawer" onClick={(event) => event.stopPropagation()}><div className="drawer-handle" /><div className="drawer-heading"><div><p className="eyebrow">SİPARİŞİNİZ</p><h2>Sepet özeti</h2></div><button className="icon-button" data-testid="close-cart-button" onClick={() => setCartOpen(false)}><X size={19} /></button></div><div className="cart-list">{cart.map((item) => <div className="cart-row" key={item.id} data-testid={`cart-item-${item.id}`}><div><strong>{itemName(item)}</strong><span>{money(item.price)}</span></div><div className="quantity-control"><button data-testid={`decrease-quantity-${item.id}`} onClick={() => changeQuantity(item.id, -1)}><Minus size={15} /></button><b data-testid={`quantity-${item.id}`}>{item.quantity}</b><button data-testid={`increase-quantity-${item.id}`} onClick={() => changeQuantity(item.id, 1)}><Plus size={15} /></button></div></div>)}</div><div className="cart-total"><span>Toplam</span><strong data-testid="cart-total">{money(totalPrice)}</strong></div><button className="primary-button checkout-button" data-testid="confirm-order-button" onClick={submitOrder} disabled={submitting || !tableId}>{submitting ? "Gönderiliyor…" : "Siparişi Onayla"}</button></section></div>}</>}
  </div>;
}