<!DOCTYPE html>
<html lang="ur">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Holasle Pants Shop</title>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700;900&family=DM+Sans:wght@300;400;500;600&display=swap" rel="stylesheet">
<style>
:root {
  --gold: #C9A84C;
  --gold-light: #F0D080;
  --dark: #0E0E0E;
  --dark2: #181818;
  --dark3: #242424;
  --white: #FAFAF8;
  --muted: #888;
  --accent: #C9A84C;
  --danger: #E24B4A;
  --success: #1D9E75;
  --radius: 12px;
}
* { margin:0; padding:0; box-sizing:border-box; }
body { font-family:'DM Sans',sans-serif; background:var(--dark); color:var(--white); min-height:100vh; }

/* ===== PAGES ===== */
.page { display:none; min-height:100vh; }
.page.active { display:block; }

/* ===== NAVBAR ===== */
nav {
  position:sticky; top:0; z-index:100;
  background:rgba(14,14,14,0.95);
  border-bottom:1px solid rgba(201,168,76,0.2);
  backdrop-filter:blur(12px);
  padding:0 5%;
  display:flex; align-items:center; justify-content:space-between;
  height:70px;
}
.nav-logo {
  font-family:'Playfair Display',serif;
  font-size:1.5rem; font-weight:900;
  color:var(--gold);
  letter-spacing:2px;
}
.nav-links { display:flex; gap:2rem; align-items:center; }
.nav-links a {
  color:var(--muted); text-decoration:none;
  font-size:0.9rem; font-weight:500;
  transition:color 0.2s;
  cursor:pointer;
}
.nav-links a:hover { color:var(--gold); }
.admin-btn {
  background:var(--gold); color:var(--dark) !important;
  padding:8px 20px; border-radius:50px;
  font-weight:600 !important;
  transition:opacity 0.2s !important;
}
.admin-btn:hover { opacity:0.85; }
.hamburger { display:none; flex-direction:column; gap:5px; cursor:pointer; }
.hamburger span { width:24px; height:2px; background:var(--white); border-radius:2px; }

/* ===== HERO ===== */
.hero {
  min-height:90vh;
  display:flex; flex-direction:column;
  align-items:center; justify-content:center;
  text-align:center;
  padding:4rem 5%;
  background: linear-gradient(160deg, #0E0E0E 0%, #1a1408 50%, #0E0E0E 100%);
  position:relative; overflow:hidden;
}
.hero::before {
  content:'';
  position:absolute; inset:0;
  background: radial-gradient(ellipse 70% 60% at 50% 40%, rgba(201,168,76,0.08), transparent);
}
.hero-badge {
  display:inline-block;
  border:1px solid rgba(201,168,76,0.4);
  color:var(--gold); font-size:0.8rem;
  padding:6px 20px; border-radius:50px;
  margin-bottom:1.5rem; letter-spacing:3px;
  text-transform:uppercase;
}
.hero h1 {
  font-family:'Playfair Display',serif;
  font-size:clamp(3rem,8vw,6rem);
  font-weight:900; line-height:1.05;
  margin-bottom:1rem;
}
.hero h1 span { color:var(--gold); }
.hero p { color:var(--muted); font-size:1.1rem; max-width:500px; margin:0 auto 2.5rem; }
.hero-cta {
  display:flex; gap:1rem; flex-wrap:wrap; justify-content:center;
}
.btn-gold {
  background:var(--gold); color:var(--dark);
  padding:14px 36px; border-radius:50px;
  font-weight:600; font-size:1rem;
  border:none; cursor:pointer;
  transition:transform 0.2s, opacity 0.2s;
  text-decoration:none; display:inline-block;
}
.btn-gold:hover { transform:translateY(-2px); opacity:0.9; }
.btn-outline {
  border:1px solid rgba(201,168,76,0.5);
  color:var(--gold); background:transparent;
  padding:14px 36px; border-radius:50px;
  font-weight:500; font-size:1rem;
  cursor:pointer; transition:all 0.2s;
  text-decoration:none; display:inline-block;
}
.btn-outline:hover { background:rgba(201,168,76,0.1); }

/* ===== LOCATION STRIP ===== */
.location-strip {
  background:var(--dark2);
  border-top:1px solid rgba(201,168,76,0.15);
  border-bottom:1px solid rgba(201,168,76,0.15);
  padding:1rem 5%;
  display:flex; align-items:center; gap:1rem;
  flex-wrap:wrap;
}
.location-strip .icon { color:var(--gold); font-size:1.3rem; }
.location-strip p { color:var(--muted); font-size:0.9rem; }
.location-strip strong { color:var(--white); }

/* ===== PAYMENT STRIP ===== */
.payment-strip {
  background:var(--dark3);
  padding:1.5rem 5%;
  display:flex; flex-wrap:wrap; gap:1.5rem; align-items:center;
  justify-content:center;
  border-bottom:1px solid rgba(201,168,76,0.1);
}
.payment-strip h4 { color:var(--muted); font-size:0.85rem; width:100%; text-align:center; letter-spacing:2px; text-transform:uppercase; }
.pay-badge {
  background:var(--dark2); border:1px solid rgba(201,168,76,0.25);
  padding:10px 20px; border-radius:10px;
  display:flex; align-items:center; gap:8px;
  font-size:0.9rem; font-weight:500;
  color:var(--white);
}
.pay-badge .pay-icon { font-size:1.4rem; }

/* ===== PRODUCTS ===== */
.section { padding:5rem 5%; }
.section-title {
  font-family:'Playfair Display',serif;
  font-size:clamp(1.8rem,4vw,2.8rem);
  margin-bottom:0.5rem;
}
.section-sub { color:var(--muted); margin-bottom:3rem; }
.products-grid {
  display:grid;
  grid-template-columns:repeat(auto-fill, minmax(260px,1fr));
  gap:1.5rem;
}
.product-card {
  background:var(--dark2);
  border:1px solid rgba(201,168,76,0.12);
  border-radius:var(--radius);
  overflow:hidden;
  transition:transform 0.3s, border-color 0.3s;
  cursor:pointer;
}
.product-card:hover { transform:translateY(-6px); border-color:rgba(201,168,76,0.4); }
.product-img {
  width:100%; aspect-ratio:3/4; object-fit:cover;
  background:var(--dark3);
  display:flex; align-items:center; justify-content:center;
  font-size:4rem;
  min-height:200px;
}
.product-img img { width:100%; height:100%; object-fit:cover; }
.product-info { padding:1rem; }
.product-name { font-weight:600; font-size:1rem; margin-bottom:0.3rem; }
.product-desc { color:var(--muted); font-size:0.85rem; margin-bottom:0.8rem; }
.product-bottom { display:flex; align-items:center; justify-content:space-between; }
.product-price { color:var(--gold); font-size:1.1rem; font-weight:700; }
.product-sizes { display:flex; gap:4px; flex-wrap:wrap; margin:0.5rem 0; }
.size-tag {
  border:1px solid rgba(201,168,76,0.3);
  color:var(--muted); font-size:0.72rem;
  padding:2px 8px; border-radius:4px;
}
.btn-add {
  background:var(--gold); color:var(--dark);
  border:none; padding:8px 16px; border-radius:8px;
  font-weight:600; font-size:0.85rem;
  cursor:pointer; transition:opacity 0.2s;
}
.btn-add:hover { opacity:0.85; }
.badge-new {
  background:var(--gold); color:var(--dark);
  font-size:0.7rem; font-weight:700;
  padding:3px 10px; border-radius:50px;
  display:inline-block; margin-bottom:0.5rem;
  letter-spacing:1px;
}
.badge-sale {
  background:var(--danger); color:#fff;
  font-size:0.7rem; font-weight:700;
  padding:3px 10px; border-radius:50px;
  display:inline-block; margin-bottom:0.5rem;
  margin-left:4px; letter-spacing:1px;
}

/* ===== FOOTER ===== */
footer {
  background:var(--dark2);
  border-top:1px solid rgba(201,168,76,0.15);
  padding:3rem 5% 1.5rem;
}
.footer-grid {
  display:grid; grid-template-columns:repeat(auto-fit,minmax(200px,1fr));
  gap:2rem; margin-bottom:2rem;
}
.footer-logo {
  font-family:'Playfair Display',serif;
  font-size:1.4rem; font-weight:900; color:var(--gold); margin-bottom:0.8rem;
}
.footer h5 { color:var(--gold); font-size:0.85rem; letter-spacing:2px; text-transform:uppercase; margin-bottom:1rem; }
.footer p, .footer a { color:var(--muted); font-size:0.9rem; line-height:1.8; text-decoration:none; display:block; }
.footer a:hover { color:var(--gold); }
.footer-bottom { border-top:1px solid rgba(255,255,255,0.06); padding-top:1rem; text-align:center; color:var(--muted); font-size:0.8rem; }

/* ===== MODAL ===== */
.modal-overlay {
  position:fixed; inset:0; z-index:999;
  background:rgba(0,0,0,0.85);
  display:none; align-items:center; justify-content:center;
  padding:1rem;
}
.modal-overlay.open { display:flex; }
.modal {
  background:var(--dark2); border:1px solid rgba(201,168,76,0.3);
  border-radius:var(--radius); padding:2rem;
  width:100%; max-width:420px; position:relative;
}
.modal h3 { font-family:'Playfair Display',serif; font-size:1.5rem; margin-bottom:1rem; }
.modal-close {
  position:absolute; top:1rem; right:1rem;
  background:none; border:none; color:var(--muted);
  font-size:1.3rem; cursor:pointer;
}
.order-form label { display:block; color:var(--muted); font-size:0.85rem; margin-bottom:4px; margin-top:12px; }
.order-form input, .order-form select, .order-form textarea {
  width:100%; background:var(--dark3); border:1px solid rgba(201,168,76,0.2);
  color:var(--white); padding:10px 14px; border-radius:8px;
  font-size:0.95rem; font-family:'DM Sans',sans-serif;
  outline:none;
}
.order-form input:focus, .order-form select:focus { border-color:var(--gold); }
.order-form textarea { resize:vertical; min-height:80px; }
.order-form select option { background:var(--dark3); }

/* ===== TOAST ===== */
.toast {
  position:fixed; bottom:2rem; right:2rem; z-index:9999;
  background:var(--gold); color:var(--dark);
  padding:12px 24px; border-radius:50px;
  font-weight:600; font-size:0.9rem;
  transform:translateY(100px); opacity:0;
  transition:all 0.4s;
}
.toast.show { transform:translateY(0); opacity:1; }

/* ===== ADMIN LOGIN ===== */
.admin-login-wrap {
  min-height:100vh; display:flex; align-items:center; justify-content:center;
  background: radial-gradient(ellipse at center, #1a1408, #0E0E0E);
}
.admin-login-box {
  background:var(--dark2); border:1px solid rgba(201,168,76,0.25);
  border-radius:var(--radius); padding:2.5rem;
  width:100%; max-width:380px; text-align:center;
}
.admin-login-box h2 { font-family:'Playfair Display',serif; color:var(--gold); margin-bottom:0.5rem; }
.admin-login-box p { color:var(--muted); font-size:0.9rem; margin-bottom:1.5rem; }
.login-field { text-align:left; margin-bottom:1rem; }
.login-field label { display:block; color:var(--muted); font-size:0.85rem; margin-bottom:5px; }
.login-field input {
  width:100%; background:var(--dark3); border:1px solid rgba(201,168,76,0.2);
  color:var(--white); padding:11px 14px; border-radius:8px;
  font-size:0.95rem; outline:none;
}
.login-field input:focus { border-color:var(--gold); }
.login-error { color:var(--danger); font-size:0.85rem; margin-top:0.5rem; }

/* ===== ADMIN PANEL ===== */
.admin-layout { display:flex; min-height:100vh; }
.admin-sidebar {
  width:240px; background:var(--dark2);
  border-right:1px solid rgba(201,168,76,0.1);
  padding:1.5rem 0; flex-shrink:0;
  position:sticky; top:0; height:100vh; overflow-y:auto;
}
.admin-sidebar .logo {
  font-family:'Playfair Display',serif;
  color:var(--gold); font-size:1.2rem; font-weight:900;
  padding:0 1.5rem 1.5rem;
  border-bottom:1px solid rgba(201,168,76,0.1);
  display:block;
}
.sidebar-nav { margin-top:1rem; }
.sidebar-nav a {
  display:flex; align-items:center; gap:10px;
  padding:12px 1.5rem; color:var(--muted);
  text-decoration:none; font-size:0.9rem;
  transition:all 0.2s; cursor:pointer;
}
.sidebar-nav a:hover, .sidebar-nav a.active {
  color:var(--gold); background:rgba(201,168,76,0.07);
  border-left:3px solid var(--gold);
}
.sidebar-nav a .icon { width:18px; text-align:center; }
.admin-main { flex:1; padding:2rem; overflow-y:auto; }
.admin-header {
  display:flex; align-items:center; justify-content:space-between;
  margin-bottom:2rem;
}
.admin-header h1 { font-family:'Playfair Display',serif; font-size:1.8rem; }
.admin-section { display:none; }
.admin-section.active { display:block; }

/* Admin Cards */
.stats-grid { display:grid; grid-template-columns:repeat(auto-fit,minmax(160px,1fr)); gap:1rem; margin-bottom:2rem; }
.stat-card {
  background:var(--dark2); border:1px solid rgba(201,168,76,0.12);
  border-radius:var(--radius); padding:1.25rem;
}
.stat-card .label { color:var(--muted); font-size:0.8rem; letter-spacing:1px; text-transform:uppercase; margin-bottom:0.5rem; }
.stat-card .val { font-size:1.8rem; font-weight:700; color:var(--white); }
.stat-card .sub { color:var(--muted); font-size:0.8rem; margin-top:2px; }
.stat-card.gold { border-color:rgba(201,168,76,0.4); }
.stat-card.gold .val { color:var(--gold); }

/* Admin Tables */
.admin-table-wrap { background:var(--dark2); border:1px solid rgba(201,168,76,0.12); border-radius:var(--radius); overflow:hidden; }
.admin-table { width:100%; border-collapse:collapse; }
.admin-table th {
  background:var(--dark3); text-align:left;
  padding:12px 16px; color:var(--muted);
  font-size:0.8rem; letter-spacing:1px; text-transform:uppercase;
  border-bottom:1px solid rgba(201,168,76,0.1);
}
.admin-table td {
  padding:14px 16px; font-size:0.9rem;
  border-bottom:1px solid rgba(255,255,255,0.04);
  vertical-align:middle;
}
.admin-table tr:last-child td { border-bottom:none; }
.admin-table tr:hover td { background:rgba(201,168,76,0.03); }
.status-badge {
  display:inline-block; padding:4px 12px; border-radius:50px;
  font-size:0.75rem; font-weight:600; text-transform:uppercase; letter-spacing:0.5px;
}
.status-pending { background:rgba(239,159,39,0.15); color:#EF9F27; }
.status-confirmed { background:rgba(29,158,117,0.15); color:#1D9E75; }
.status-cancelled { background:rgba(226,75,74,0.15); color:#E24B4A; }
.status-delivered { background:rgba(201,168,76,0.15); color:var(--gold); }

/* Admin Forms */
.admin-form-card {
  background:var(--dark2); border:1px solid rgba(201,168,76,0.12);
  border-radius:var(--radius); padding:1.5rem;
}
.admin-form-card h3 { margin-bottom:1.2rem; font-size:1.1rem; }
.form-grid { display:grid; grid-template-columns:repeat(auto-fit,minmax(220px,1fr)); gap:1rem; }
.form-group { display:flex; flex-direction:column; gap:5px; }
.form-group label { color:var(--muted); font-size:0.85rem; }
.form-group input, .form-group select, .form-group textarea {
  background:var(--dark3); border:1px solid rgba(201,168,76,0.2);
  color:var(--white); padding:10px 14px; border-radius:8px;
  font-size:0.9rem; font-family:'DM Sans',sans-serif; outline:none;
}
.form-group input:focus, .form-group select:focus, .form-group textarea:focus { border-color:var(--gold); }
.form-group select option { background:var(--dark3); }
.form-group textarea { resize:vertical; min-height:80px; }
.form-actions { margin-top:1.5rem; display:flex; gap:1rem; flex-wrap:wrap; }
.btn-admin-save {
  background:var(--gold); color:var(--dark);
  border:none; padding:10px 24px; border-radius:8px;
  font-weight:600; cursor:pointer; font-size:0.9rem;
  transition:opacity 0.2s;
}
.btn-admin-save:hover { opacity:0.85; }
.btn-admin-del {
  background:rgba(226,75,74,0.15); color:var(--danger);
  border:1px solid rgba(226,75,74,0.3); padding:10px 24px;
  border-radius:8px; font-weight:600; cursor:pointer; font-size:0.9rem;
}
.btn-admin-del:hover { background:rgba(226,75,74,0.25); }
.btn-admin-outline {
  background:transparent; color:var(--muted);
  border:1px solid rgba(255,255,255,0.1); padding:10px 24px;
  border-radius:8px; cursor:pointer; font-size:0.9rem;
}

/* Product thumb in admin */
.prod-thumb {
  width:40px; height:50px; border-radius:6px;
  background:var(--dark3); object-fit:cover;
  display:inline-flex; align-items:center; justify-content:center;
  font-size:1.3rem; overflow:hidden;
}
.prod-thumb img { width:100%; height:100%; object-fit:cover; }
.action-btns { display:flex; gap:6px; }
.btn-edit { background:rgba(201,168,76,0.12); color:var(--gold); border:none; padding:6px 14px; border-radius:6px; font-size:0.8rem; cursor:pointer; }
.btn-del { background:rgba(226,75,74,0.12); color:var(--danger); border:none; padding:6px 14px; border-radius:6px; font-size:0.8rem; cursor:pointer; }

/* Img upload box */
.img-upload-box {
  border:2px dashed rgba(201,168,76,0.3); border-radius:10px;
  padding:2rem; text-align:center; cursor:pointer;
  transition:border-color 0.2s; margin-bottom:1rem;
}
.img-upload-box:hover { border-color:var(--gold); }
.img-upload-box input { display:none; }
.img-preview { max-width:120px; max-height:140px; border-radius:8px; margin-top:0.8rem; object-fit:cover; }

/* Section tabs for admin */
.admin-tab-row { display:flex; gap:0.5rem; flex-wrap:wrap; margin-bottom:1.5rem; }
.admin-tab {
  padding:8px 20px; border-radius:50px; font-size:0.85rem;
  border:1px solid rgba(255,255,255,0.1); color:var(--muted);
  cursor:pointer; background:none; transition:all 0.2s;
}
.admin-tab.active { background:var(--gold); color:var(--dark); border-color:var(--gold); font-weight:600; }

/* Responsive */
@media(max-width:768px){
  .nav-links { display:none; }
  .hamburger { display:flex; }
  .admin-sidebar { display:none; }
  .admin-layout { flex-direction:column; }
  .admin-main { padding:1rem; }
}
.mobile-menu {
  display:none; position:fixed; inset:0; z-index:200;
  background:var(--dark2); padding:2rem;
  flex-direction:column; gap:1.5rem;
}
.mobile-menu.open { display:flex; }
.mobile-menu a {
  color:var(--white); font-size:1.2rem;
  text-decoration:none; cursor:pointer;
  border-bottom:1px solid rgba(255,255,255,0.05); padding-bottom:0.8rem;
}
</style>
</head>
<body>

<!-- TOAST -->
<div class="toast" id="toast"></div>

<!-- ORDER MODAL -->
<div class="modal-overlay" id="orderModal">
  <div class="modal">
    <button class="modal-close" onclick="closeModal()">✕</button>
    <h3>Order Place Karein</h3>
    <p style="color:var(--muted);font-size:0.85rem;margin-bottom:1rem;" id="modalPantName"></p>
    <div class="order-form">
      <label>Aapka Naam</label>
      <input type="text" id="oName" placeholder="Naam likhein...">
      <label>Phone Number</label>
      <input type="tel" id="oPhone" placeholder="+92 3XX XXXXXXX">
      <label>Delivery Address</label>
      <textarea id="oAddress" placeholder="Poora address likhein..."></textarea>
      <label>Size</label>
      <select id="oSize">
        <option>28</option><option>30</option><option>32</option>
        <option>34</option><option>36</option><option>38</option><option>40</option>
      </select>
      <label>Payment Method</label>
      <select id="oPayment">
        <option value="jazzcash">JazzCash</option>
        <option value="easypaisa">EasyPaisa</option>
        <option value="bank">Bank Transfer</option>
        <option value="cod">Cash on Delivery</option>
      </select>
      <label>Notes (Optional)</label>
      <input type="text" id="oNotes" placeholder="Koi khaas hukum...">
      <div style="margin-top:1.5rem;">
        <button class="btn-gold" style="width:100%;padding:13px;" onclick="placeOrder()">✓ Order Confirm Karein</button>
      </div>
    </div>
  </div>
</div>

<!-- MOBILE MENU -->
<div class="mobile-menu" id="mobileMenu">
  <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:1rem;">
    <span style="font-family:'Playfair Display',serif;color:var(--gold);font-size:1.3rem;font-weight:900;">HOLASLE</span>
    <button onclick="closeMobileMenu()" style="background:none;border:none;color:var(--white);font-size:1.5rem;cursor:pointer;">✕</button>
  </div>
  <a onclick="scrollTo('hero');closeMobileMenu()">Home</a>
  <a onclick="scrollTo('products');closeMobileMenu()">Pants Collection</a>
  <a onclick="scrollTo('payment');closeMobileMenu()">Payment</a>
  <a onclick="scrollTo('contact');closeMobileMenu()">Contact</a>
  <a onclick="showAdminLogin();closeMobileMenu()" style="color:var(--gold)!important;">Admin Panel</a>
</div>

<!-- =============================== -->
<!--        CUSTOMER PAGE            -->
<!-- =============================== -->
<div class="page active" id="customerPage">

  <!-- NAV -->
  <nav>
    <div class="nav-logo">HOLASLE</div>
    <div class="nav-links">
      <a onclick="scrollTo('hero')">Home</a>
      <a onclick="scrollTo('products')">Collection</a>
      <a onclick="scrollTo('payment')">Payment</a>
      <a onclick="scrollTo('contact')">Contact</a>
      <a class="admin-btn" onclick="showAdminLogin()">Admin</a>
    </div>
    <div class="hamburger" onclick="openMobileMenu()">
      <span></span><span></span><span></span>
    </div>
  </nav>

  <!-- HERO -->
  <section class="hero" id="hero">
    <div class="hero-badge">Premium Quality ✦ Best Price</div>
    <h1>Aaj Hi Pehno<br><span>Best Pants</span></h1>
    <p>Har design, har size — Lahore ki sabse premium pants ki dukaan</p>
    <div class="hero-cta">
      <button class="btn-gold" onclick="scrollTo('products')">Collection Dekhein</button>
      <button class="btn-outline" onclick="scrollTo('contact')">Humse Miley</button>
    </div>
  </section>

  <!-- LOCATION -->
  <div class="location-strip" id="locationStrip">
    <span class="icon">📍</span>
    <p><strong id="shopLocation">Loading...</strong> — <span id="shopHours">Mon-Sat: 9:00 AM – 9:00 PM</span></p>
    <span style="color:var(--muted);font-size:0.85rem;" id="shopPhone"></span>
  </div>

  <!-- PAYMENT -->
  <div class="payment-strip" id="payment">
    <h4>Hamari Payment Methods</h4>
    <div class="pay-badge"><span class="pay-icon">💳</span> JazzCash</div>
    <div class="pay-badge"><span class="pay-icon">📱</span> EasyPaisa</div>
    <div class="pay-badge"><span class="pay-icon">🏦</span> Bank Transfer</div>
    <div class="pay-badge"><span class="pay-icon">💵</span> Cash on Delivery</div>
  </div>

  <!-- PRODUCTS -->
  <section class="section" id="products">
    <div class="hero-badge">Our Collection</div>
    <h2 class="section-title">Pants Collection</h2>
    <p class="section-sub">Har mausam, har style ke liye best pants</p>
    <div class="products-grid" id="productsGrid">
      <!-- JS se load hoga -->
    </div>
  </section>

  <!-- CONTACT/FOOTER -->
  <footer id="contact">
    <div class="footer-grid">
      <div>
        <div class="footer-logo">HOLASLE</div>
        <p>Premium pants ki dukaan. Quality se koi compromise nahi.</p>
      </div>
      <div>
        <h5>Quick Links</h5>
        <a onclick="scrollTo('products')">Pants Collection</a>
        <a onclick="scrollTo('payment')">Payment Options</a>
        <a onclick="scrollTo('hero')">Home</a>
      </div>
      <div>
        <h5>Contact</h5>
        <p id="footerLocation">📍 Lahore, Pakistan</p>
        <p id="footerPhone">📞 Loading...</p>
        <p id="footerHours">🕐 Mon-Sat: 9AM – 9PM</p>
      </div>
      <div>
        <h5>Payment</h5>
        <p>JazzCash</p>
        <p>EasyPaisa</p>
        <p>Bank Transfer</p>
        <p>Cash on Delivery</p>
      </div>
    </div>
    <div class="footer-bottom">
      <p>© 2025 Holasle Pants Shop. All Rights Reserved.</p>
    </div>
  </footer>
</div>

<!-- =============================== -->
<!--         ADMIN LOGIN             -->
<!-- =============================== -->
<div class="page" id="adminLoginPage">
  <div class="admin-login-wrap">
    <div class="admin-login-box">
      <div style="font-size:2.5rem;margin-bottom:1rem;">🔒</div>
      <h2>Admin Panel</h2>
      <p>Password daal kar login karein</p>
      <div class="login-field">
        <label>Password</label>
        <input type="password" id="loginPass" placeholder="Password..." onkeypress="if(event.key==='Enter')doLogin()">
      </div>
      <div class="login-error" id="loginError"></div>
      <button class="btn-gold" style="width:100%;margin-top:1rem;padding:12px;" onclick="doLogin()">Login Karein</button>
      <div style="margin-top:1rem;">
        <a onclick="showPage('customerPage')" style="color:var(--muted);font-size:0.85rem;cursor:pointer;">← Wapas Shop Par Jaein</a>
      </div>
    </div>
  </div>
</div>

<!-- =============================== -->
<!--         ADMIN PANEL             -->
<!-- =============================== -->
<div class="page" id="adminPage">
  <div class="admin-layout">
    <!-- SIDEBAR -->
    <aside class="admin-sidebar">
      <span class="logo">⚡ HOLASLE</span>
      <nav class="sidebar-nav">
        <a class="active" onclick="showAdminSection('dashboard',this)"><span class="icon">📊</span> Dashboard</a>
        <a onclick="showAdminSection('orders',this)"><span class="icon">📦</span> Orders</a>
        <a onclick="showAdminSection('products',this)"><span class="icon">👖</span> Pants Manage</a>
        <a onclick="showAdminSection('addProduct',this)"><span class="icon">➕</span> New Pant Add</a>
        <a onclick="showAdminSection('settings',this)"><span class="icon">⚙️</span> Settings</a>
        <a onclick="adminLogout()" style="margin-top:auto;color:#E24B4A;"><span class="icon">🚪</span> Logout</a>
      </nav>
    </aside>

    <!-- MAIN -->
    <main class="admin-main">
      <div class="admin-header">
        <h1 id="adminSectionTitle">Dashboard</h1>
        <div style="color:var(--muted);font-size:0.85rem;">Admin: Salman</div>
      </div>

      <!-- DASHBOARD -->
      <div class="admin-section active" id="sec-dashboard">
        <div class="stats-grid">
          <div class="stat-card gold">
            <div class="label">Total Orders</div>
            <div class="val" id="statOrders">0</div>
            <div class="sub">Aaj tak</div>
          </div>
          <div class="stat-card">
            <div class="label">Total Products</div>
            <div class="val" id="statProducts">0</div>
            <div class="sub">Active listings</div>
          </div>
          <div class="stat-card">
            <div class="label">Pending Orders</div>
            <div class="val" id="statPending">0</div>
            <div class="sub">Processing</div>
          </div>
          <div class="stat-card">
            <div class="label">Delivered</div>
            <div class="val" id="statDelivered">0</div>
            <div class="sub">Completed</div>
          </div>
        </div>

        <h3 style="margin-bottom:1rem;font-size:1rem;color:var(--muted);">Recent Orders</h3>
        <div class="admin-table-wrap">
          <table class="admin-table">
            <thead><tr>
              <th>Order #</th><th>Customer</th><th>Product</th><th>Amount</th><th>Status</th><th>Action</th>
            </tr></thead>
            <tbody id="dashOrderTable">
              <tr><td colspan="6" style="text-align:center;color:var(--muted);padding:2rem;">Abhi koi order nahi hai</td></tr>
            </tbody>
          </table>
        </div>
      </div>

      <!-- ORDERS -->
      <div class="admin-section" id="sec-orders">
        <div class="admin-tab-row">
          <button class="admin-tab active" onclick="filterOrders('all',this)">All Orders</button>
          <button class="admin-tab" onclick="filterOrders('pending',this)">Pending</button>
          <button class="admin-tab" onclick="filterOrders('confirmed',this)">Confirmed</button>
          <button class="admin-tab" onclick="filterOrders('delivered',this)">Delivered</button>
          <button class="admin-tab" onclick="filterOrders('cancelled',this)">Cancelled</button>
        </div>
        <div class="admin-table-wrap">
          <table class="admin-table">
            <thead><tr>
              <th>Order #</th><th>Customer</th><th>Phone</th><th>Product</th><th>Size</th><th>Payment</th><th>Status</th><th>Action</th>
            </tr></thead>
            <tbody id="ordersTable"></tbody>
          </table>
        </div>
      </div>

      <!-- PRODUCTS LIST -->
      <div class="admin-section" id="sec-products">
        <div style="margin-bottom:1rem;display:flex;justify-content:flex-end;">
          <button class="btn-gold" onclick="showAdminSection('addProduct',document.querySelector('[onclick*=addProduct]'))">+ New Pant Add Karein</button>
        </div>
        <div class="admin-table-wrap">
          <table class="admin-table">
            <thead><tr>
              <th>Photo</th><th>Name</th><th>Price</th><th>Sizes</th><th>Status</th><th>Actions</th>
            </tr></thead>
            <tbody id="productsTable"></tbody>
          </table>
        </div>
      </div>

      <!-- ADD PRODUCT -->
      <div class="admin-section" id="sec-addProduct">
        <div class="admin-form-card">
          <h3 id="productFormTitle">Naya Pant Add Karein</h3>
          <input type="hidden" id="editProductId">

          <div style="margin-bottom:1rem;">
            <label style="color:var(--muted);font-size:0.85rem;display:block;margin-bottom:8px;">Product Photo</label>
            <div class="img-upload-box" onclick="document.getElementById('photoInput').click()">
              <input type="file" id="photoInput" accept="image/*" onchange="previewPhoto(event)">
              <div id="uploadPrompt">
                <div style="font-size:2rem;margin-bottom:0.5rem;">📸</div>
                <p style="color:var(--muted);font-size:0.9rem;">Photo upload karein ya yahan click karein</p>
              </div>
              <img id="photoPreview" class="img-preview" style="display:none;">
            </div>
          </div>

          <div class="form-grid">
            <div class="form-group">
              <label>Pant Ka Naam *</label>
              <input type="text" id="pName" placeholder="Jaise: Slim Fit Chino">
            </div>
            <div class="form-group">
              <label>Price (PKR) *</label>
              <input type="number" id="pPrice" placeholder="2500">
            </div>
            <div class="form-group">
              <label>Category</label>
              <select id="pCategory">
                <option>Chino Pants</option>
                <option>Denim Jeans</option>
                <option>Formal Pants</option>
                <option>Cargo Pants</option>
                <option>Casual Pants</option>
                <option>Trouser</option>
              </select>
            </div>
            <div class="form-group">
              <label>Status</label>
              <select id="pStatus">
                <option value="active">Active (Visible)</option>
                <option value="hidden">Hidden</option>
              </select>
            </div>
          </div>

          <div class="form-group" style="margin-top:1rem;">
            <label>Description</label>
            <textarea id="pDesc" placeholder="Pant ki khasiyat likhein..."></textarea>
          </div>

          <div class="form-group" style="margin-top:1rem;">
            <label>Available Sizes (tick karein)</label>
            <div style="display:flex;flex-wrap:wrap;gap:8px;margin-top:6px;" id="sizesCheck">
              <!-- JS se -->
            </div>
          </div>

          <div class="form-group" style="margin-top:1rem;">
            <label>Badge</label>
            <select id="pBadge">
              <option value="">Koi Badge Nahi</option>
              <option value="new">NEW</option>
              <option value="sale">SALE</option>
              <option value="bestseller">BESTSELLER</option>
            </select>
          </div>

          <div class="form-actions">
            <button class="btn-admin-save" onclick="saveProduct()">💾 Save Karein</button>
            <button class="btn-admin-outline" onclick="clearProductForm()">Reset</button>
          </div>
        </div>
      </div>

      <!-- SETTINGS -->
      <div class="admin-section" id="sec-settings">
        <div style="display:grid;gap:1.5rem;">

          <div class="admin-form-card">
            <h3>🏪 Shop Ki Information</h3>
            <div class="form-grid">
              <div class="form-group">
                <label>Shop Ka Naam</label>
                <input type="text" id="sName" placeholder="Holasle Pants Shop">
              </div>
              <div class="form-group">
                <label>Phone Number</label>
                <input type="text" id="sPhone" placeholder="+92 3XX XXXXXXX">
              </div>
            </div>
            <div class="form-group" style="margin-top:1rem;">
              <label>Address / Location</label>
              <textarea id="sAddress" placeholder="Poora address likhein..."></textarea>
            </div>
            <div class="form-grid" style="margin-top:1rem;">
              <div class="form-group">
                <label>Opening Hours</label>
                <input type="text" id="sHours" placeholder="Mon-Sat: 9AM – 9PM">
              </div>
            </div>
            <div class="form-actions">
              <button class="btn-admin-save" onclick="saveSettings()">💾 Save Karein</button>
            </div>
          </div>

          <div class="admin-form-card">
            <h3>💳 Payment Details</h3>
            <div class="form-grid">
              <div class="form-group">
                <label>JazzCash Number</label>
                <input type="text" id="pJazz" placeholder="03XX XXXXXXX">
              </div>
              <div class="form-group">
                <label>EasyPaisa Number</label>
                <input type="text" id="pEasy" placeholder="03XX XXXXXXX">
              </div>
              <div class="form-group">
                <label>Bank Account Number</label>
                <input type="text" id="pBank" placeholder="IBAN ya Account Number">
              </div>
              <div class="form-group">
                <label>Bank Name</label>
                <input type="text" id="pBankName" placeholder="Meezan / HBL / UBL...">
              </div>
            </div>
            <div class="form-actions">
              <button class="btn-admin-save" onclick="savePaymentSettings()">💾 Save Karein</button>
            </div>
          </div>

          <div class="admin-form-card">
            <h3>🔒 Admin Password Change</h3>
            <div class="form-grid">
              <div class="form-group">
                <label>Purana Password</label>
                <input type="password" id="oldPass" placeholder="Purana password...">
              </div>
              <div class="form-group">
                <label>Naya Password</label>
                <input type="password" id="newPass" placeholder="Naya password...">
              </div>
            </div>
            <div class="form-actions">
              <button class="btn-admin-save" onclick="changePassword()">🔒 Password Change Karein</button>
            </div>
          </div>

        </div>
      </div>
    </main>
  </div>
</div>

<script>
// ===== STATE =====
let state = {
  password: 'salman',
  products: [
    { id:1, name:'Slim Fit Chino', price:2800, category:'Chino Pants', desc:'Lightweight, comfortable aur stylish chino pant.', sizes:['28','30','32','34','36'], badge:'bestseller', status:'active', photo:'' },
    { id:2, name:'Classic Denim Jeans', price:3200, category:'Denim Jeans', desc:'Premium denim, dark wash. Har occasion ke liye perfect.', sizes:['30','32','34','36','38'], badge:'new', status:'active', photo:'' },
    { id:3, name:'Formal Dress Pant', price:2500, category:'Formal Pants', desc:'Office aur shaadi ka perfect choice. Sharper look.', sizes:['28','30','32','34','36','38'], badge:'', status:'active', photo:'' },
    { id:4, name:'Cargo Combat Pant', price:3500, category:'Cargo Pants', desc:'Durable aur stylish cargo. Bohot saari pockets.', sizes:['30','32','34','36'], badge:'new', status:'active', photo:'' },
  ],
  orders: [],
  settings: {
    shopName: 'Holasle Pants Shop',
    phone: '+92 311 1234567',
    address: 'Liberty Market, Lahore, Punjab, Pakistan',
    hours: 'Mon-Sat: 9:00 AM – 9:00 PM',
    jazz: '', easy: '', bank: '', bankName: ''
  },
  currentOrderProduct: null,
  orderCounter: 1000,
  editingProductId: null
};

// ===== LOAD FROM STORAGE =====
function loadState() {
  try {
    const saved = localStorage.getItem('holasle_state');
    if(saved) {
      const parsed = JSON.parse(saved);
      state = {...state, ...parsed};
    }
  } catch(e) {}
}
function saveState() {
  try { localStorage.setItem('holasle_state', JSON.stringify(state)); } catch(e) {}
}

// ===== PAGE SWITCHING =====
function showPage(id) {
  document.querySelectorAll('.page').forEach(p => p.classList.remove('active'));
  document.getElementById(id).classList.add('active');
  window.scrollTo(0,0);
}

function scrollTo(id) {
  const el = document.getElementById(id);
  if(el) el.scrollIntoView({behavior:'smooth'});
}

// ===== MOBILE MENU =====
function openMobileMenu() { document.getElementById('mobileMenu').classList.add('open'); }
function closeMobileMenu() { document.getElementById('mobileMenu').classList.remove('open'); }

// ===== ADMIN LOGIN =====
function showAdminLogin() { showPage('adminLoginPage'); }
function doLogin() {
  const pass = document.getElementById('loginPass').value;
  if(pass === state.password) {
    document.getElementById('loginPass').value = '';
    document.getElementById('loginError').textContent = '';
    showPage('adminPage');
    loadAdminData();
  } else {
    document.getElementById('loginError').textContent = '❌ Galat password! Dobara try karein.';
  }
}
function adminLogout() { showPage('customerPage'); }

// ===== ADMIN SECTIONS =====
function showAdminSection(name, el) {
  document.querySelectorAll('.admin-section').forEach(s => s.classList.remove('active'));
  document.querySelectorAll('.sidebar-nav a').forEach(a => a.classList.remove('active'));
  document.getElementById('sec-'+name).classList.add('active');
  if(el) el.classList.add('active');
  const titles = {dashboard:'Dashboard',orders:'Orders Management',products:'Pants Management',addProduct:'Pant Add / Edit',settings:'Settings'};
  document.getElementById('adminSectionTitle').textContent = titles[name]||name;
  if(name==='products') renderAdminProducts();
  if(name==='orders') renderOrders('all');
  if(name==='settings') loadSettingsForm();
  if(name==='addProduct') { clearProductForm(); renderSizesCheck(); }
  if(name==='dashboard') renderDashboard();
}

// ===== TOAST =====
function showToast(msg) {
  const t = document.getElementById('toast');
  t.textContent = msg; t.classList.add('show');
  setTimeout(() => t.classList.remove('show'), 3000);
}

// ===== PRODUCTS =====
function renderProducts() {
  const grid = document.getElementById('productsGrid');
  const active = state.products.filter(p => p.status === 'active');
  if(!active.length) { grid.innerHTML = '<p style="color:var(--muted)">Abhi koi product nahi hai.</p>'; return; }
  grid.innerHTML = active.map(p => `
    <div class="product-card" onclick="openOrder(${p.id})">
      <div class="product-img">
        ${p.photo ? `<img src="${p.photo}" alt="${p.name}">` : '👖'}
      </div>
      <div class="product-info">
        ${p.badge === 'new' ? '<span class="badge-new">NEW</span>' : ''}
        ${p.badge === 'sale' ? '<span class="badge-sale">SALE</span>' : ''}
        ${p.badge === 'bestseller' ? '<span class="badge-new">BESTSELLER</span>' : ''}
        <div class="product-name">${p.name}</div>
        <div class="product-desc">${p.desc}</div>
        <div class="product-sizes">${p.sizes.map(s=>`<span class="size-tag">${s}</span>`).join('')}</div>
        <div class="product-bottom">
          <div class="product-price">PKR ${Number(p.price).toLocaleString()}</div>
          <button class="btn-add" onclick="event.stopPropagation();openOrder(${p.id})">Order Karein</button>
        </div>
      </div>
    </div>
  `).join('');
}

// ===== ORDER MODAL =====
function openOrder(productId) {
  const p = state.products.find(x => x.id === productId);
  if(!p) return;
  state.currentOrderProduct = p;
  document.getElementById('modalPantName').textContent = `${p.name} — PKR ${Number(p.price).toLocaleString()}`;
  // populate sizes
  const sel = document.getElementById('oSize');
  sel.innerHTML = p.sizes.map(s=>`<option>${s}</option>`).join('');
  document.getElementById('orderModal').classList.add('open');
}
function closeModal() { document.getElementById('orderModal').classList.remove('open'); }

function placeOrder() {
  const name = document.getElementById('oName').value.trim();
  const phone = document.getElementById('oPhone').value.trim();
  const address = document.getElementById('oAddress').value.trim();
  const size = document.getElementById('oSize').value;
  const payment = document.getElementById('oPayment').value;
  const notes = document.getElementById('oNotes').value.trim();
  if(!name || !phone || !address) { showToast('❌ Sab fields bhar dein!'); return; }
  const p = state.currentOrderProduct;
  const order = {
    id: '#' + (++state.orderCounter),
    customer: name, phone, address, size,
    product: p.name, price: p.price,
    payment, notes, status: 'pending',
    date: new Date().toLocaleDateString('ur-PK')
  };
  state.orders.unshift(order);
  saveState();
  closeModal();
  showToast('✅ Order place ho gaya! Jald contact karein ge.');
  document.getElementById('oName').value='';
  document.getElementById('oPhone').value='';
  document.getElementById('oAddress').value='';
  document.getElementById('oNotes').value='';
}

// ===== ADMIN RENDER =====
function loadAdminData() {
  renderDashboard();
  updateLocation();
}

function renderDashboard() {
  document.getElementById('statOrders').textContent = state.orders.length;
  document.getElementById('statProducts').textContent = state.products.filter(p=>p.status==='active').length;
  document.getElementById('statPending').textContent = state.orders.filter(o=>o.status==='pending').length;
  document.getElementById('statDelivered').textContent = state.orders.filter(o=>o.status==='delivered').length;
  const tbody = document.getElementById('dashOrderTable');
  const recent = state.orders.slice(0,8);
  if(!recent.length) { tbody.innerHTML = '<tr><td colspan="6" style="text-align:center;color:var(--muted);padding:2rem;">Abhi koi order nahi hai</td></tr>'; return; }
  tbody.innerHTML = recent.map(o => `
    <tr>
      <td>${o.id}</td>
      <td>${o.customer}</td>
      <td>${o.product}</td>
      <td>PKR ${Number(o.price).toLocaleString()}</td>
      <td><span class="status-badge status-${o.status}">${statusLabel(o.status)}</span></td>
      <td>
        <select onchange="changeOrderStatus('${o.id}',this.value)" style="background:var(--dark3);border:1px solid rgba(201,168,76,0.2);color:var(--white);padding:4px 8px;border-radius:6px;font-size:0.8rem;">
          <option value="pending" ${o.status==='pending'?'selected':''}>Pending</option>
          <option value="confirmed" ${o.status==='confirmed'?'selected':''}>Confirmed</option>
          <option value="delivered" ${o.status==='delivered'?'selected':''}>Delivered</option>
          <option value="cancelled" ${o.status==='cancelled'?'selected':''}>Cancelled</option>
        </select>
      </td>
    </tr>
  `).join('');
}

function statusLabel(s) { return {pending:'Pending',confirmed:'Confirmed',delivered:'Delivered',cancelled:'Cancelled'}[s]||s; }

let currentOrderFilter = 'all';
function filterOrders(filter, el) {
  currentOrderFilter = filter;
  document.querySelectorAll('.admin-tab').forEach(t => t.classList.remove('active'));
  if(el) el.classList.add('active');
  renderOrders(filter);
}

function renderOrders(filter) {
  const orders = filter==='all' ? state.orders : state.orders.filter(o=>o.status===filter);
  const tbody = document.getElementById('ordersTable');
  if(!orders.length) { tbody.innerHTML = '<tr><td colspan="8" style="text-align:center;color:var(--muted);padding:2rem;">Koi order nahi mila</td></tr>'; return; }
  tbody.innerHTML = orders.map(o => `
    <tr>
      <td>${o.id}</td>
      <td>${o.customer}</td>
      <td>${o.phone}</td>
      <td>${o.product}</td>
      <td>${o.size}</td>
      <td>${o.payment}</td>
      <td><span class="status-badge status-${o.status}">${statusLabel(o.status)}</span></td>
      <td>
        <select onchange="changeOrderStatus('${o.id}',this.value)" style="background:var(--dark3);border:1px solid rgba(201,168,76,0.2);color:var(--white);padding:4px 8px;border-radius:6px;font-size:0.8rem;">
          <option value="pending" ${o.status==='pending'?'selected':''}>Pending</option>
          <option value="confirmed" ${o.status==='confirmed'?'selected':''}>Confirmed</option>
          <option value="delivered" ${o.status==='delivered'?'selected':''}>Delivered</option>
          <option value="cancelled" ${o.status==='cancelled'?'selected':''}>Cancelled</option>
        </select>
      </td>
    </tr>
  `).join('');
}

function changeOrderStatus(id, status) {
  const o = state.orders.find(x=>x.id===id);
  if(o) { o.status = status; saveState(); renderDashboard(); }
}

function renderAdminProducts() {
  const tbody = document.getElementById('productsTable');
  tbody.innerHTML = state.products.map(p => `
    <tr>
      <td><div class="prod-thumb">${p.photo ? `<img src="${p.photo}">` : '👖'}</div></td>
      <td>${p.name}</td>
      <td>PKR ${Number(p.price).toLocaleString()}</td>
      <td>${p.sizes.join(', ')}</td>
      <td><span class="status-badge ${p.status==='active'?'status-confirmed':'status-cancelled'}">${p.status==='active'?'Active':'Hidden'}</span></td>
      <td>
        <div class="action-btns">
          <button class="btn-edit" onclick="editProduct(${p.id})">Edit</button>
          <button class="btn-del" onclick="deleteProduct(${p.id})">Delete</button>
        </div>
      </td>
    </tr>
  `).join('');
}

// ===== SIZES CHECKBOXES =====
function renderSizesCheck() {
  const sizes = ['28','30','32','34','36','38','40','42'];
  const wrap = document.getElementById('sizesCheck');
  const selected = state.editingProductId ? (state.products.find(p=>p.id===state.editingProductId)||{}).sizes||[] : [];
  wrap.innerHTML = sizes.map(s => `
    <label style="display:flex;align-items:center;gap:5px;cursor:pointer;border:1px solid rgba(201,168,76,0.2);padding:6px 14px;border-radius:8px;font-size:0.85rem;color:var(--muted);">
      <input type="checkbox" value="${s}" ${selected.includes(s)?'checked':''} style="accent-color:var(--gold);width:14px;height:14px;">
      ${s}
    </label>
  `).join('');
}

// ===== PHOTO PREVIEW =====
function previewPhoto(e) {
  const file = e.target.files[0];
  if(!file) return;
  const reader = new FileReader();
  reader.onload = function(ev) {
    const img = document.getElementById('photoPreview');
    img.src = ev.target.result;
    img.style.display = 'block';
    document.getElementById('uploadPrompt').style.display = 'none';
  };
  reader.readAsDataURL(file);
}

// ===== SAVE PRODUCT =====
function saveProduct() {
  const name = document.getElementById('pName').value.trim();
  const price = document.getElementById('pPrice').value;
  const category = document.getElementById('pCategory').value;
  const desc = document.getElementById('pDesc').value.trim();
  const status = document.getElementById('pStatus').value;
  const badge = document.getElementById('pBadge').value;
  const photo = document.getElementById('photoPreview').src || '';
  const sizes = [...document.querySelectorAll('#sizesCheck input:checked')].map(c=>c.value);

  if(!name || !price) { showToast('❌ Naam aur price zaroor likhein!'); return; }
  if(!sizes.length) { showToast('❌ Kam az kam ek size choose karein!'); return; }

  const editId = state.editingProductId;
  if(editId) {
    const idx = state.products.findIndex(p=>p.id===editId);
    if(idx>-1) {
      state.products[idx] = { ...state.products[idx], name, price:Number(price), category, desc, status, badge, sizes, photo: (photo && photo.startsWith('data:'))?photo:state.products[idx].photo };
      showToast('✅ Product update ho gaya!');
    }
  } else {
    const newId = Date.now();
    state.products.unshift({ id:newId, name, price:Number(price), category, desc, status, badge, sizes, photo: (photo&&photo.startsWith('data:'))?photo:'' });
    showToast('✅ Naya pant add ho gaya!');
  }
  saveState();
  renderProducts();
  clearProductForm();
}

function clearProductForm() {
  state.editingProductId = null;
  document.getElementById('pName').value='';
  document.getElementById('pPrice').value='';
  document.getElementById('pDesc').value='';
  document.getElementById('pBadge').value='';
  document.getElementById('pStatus').value='active';
  document.getElementById('photoPreview').src=''; 
  document.getElementById('photoPreview').style.display='none';
  document.getElementById('uploadPrompt').style.display='block';
  document.getElementById('photoInput').value='';
  document.getElementById('productFormTitle').textContent='Naya Pant Add Karein';
  renderSizesCheck();
}

function editProduct(id) {
  const p = state.products.find(x=>x.id===id);
  if(!p) return;
  state.editingProductId = id;
  showAdminSection('addProduct', document.querySelector('[onclick*=addProduct]'));
  setTimeout(() => {
    document.getElementById('pName').value = p.name;
    document.getElementById('pPrice').value = p.price;
    document.getElementById('pCategory').value = p.category;
    document.getElementById('pDesc').value = p.desc;
    document.getElementById('pStatus').value = p.status;
    document.getElementById('pBadge').value = p.badge;
    document.getElementById('productFormTitle').textContent = 'Pant Edit Karein';
    if(p.photo) {
      const img = document.getElementById('photoPreview');
      img.src = p.photo; img.style.display='block';
      document.getElementById('uploadPrompt').style.display='none';
    }
    renderSizesCheck();
  }, 100);
}

function deleteProduct(id) {
  if(!confirm('Yeh pant delete karna chahte hain?')) return;
  state.products = state.products.filter(p=>p.id!==id);
  saveState(); renderAdminProducts(); renderProducts();
  showToast('🗑️ Product delete ho gaya!');
}

// ===== SETTINGS =====
function loadSettingsForm() {
  document.getElementById('sName').value = state.settings.shopName||'';
  document.getElementById('sPhone').value = state.settings.phone||'';
  document.getElementById('sAddress').value = state.settings.address||'';
  document.getElementById('sHours').value = state.settings.hours||'';
  document.getElementById('pJazz').value = state.settings.jazz||'';
  document.getElementById('pEasy').value = state.settings.easy||'';
  document.getElementById('pBank').value = state.settings.bank||'';
  document.getElementById('pBankName').value = state.settings.bankName||'';
}

function saveSettings() {
  state.settings.shopName = document.getElementById('sName').value;
  state.settings.phone = document.getElementById('sPhone').value;
  state.settings.address = document.getElementById('sAddress').value;
  state.settings.hours = document.getElementById('sHours').value;
  saveState(); updateLocation();
  showToast('✅ Settings save ho gayi!');
}

function savePaymentSettings() {
  state.settings.jazz = document.getElementById('pJazz').value;
  state.settings.easy = document.getElementById('pEasy').value;
  state.settings.bank = document.getElementById('pBank').value;
  state.settings.bankName = document.getElementById('pBankName').value;
  saveState();
  showToast('✅ Payment settings save ho gayi!');
}

function updateLocation() {
  const s = state.settings;
  document.getElementById('shopLocation').textContent = s.address || 'Lahore, Pakistan';
  document.getElementById('shopHours').textContent = s.hours || 'Mon-Sat: 9:00 AM – 9:00 PM';
  document.getElementById('shopPhone').textContent = s.phone || '';
  document.getElementById('footerLocation').textContent = '📍 ' + (s.address||'Lahore, Pakistan');
  document.getElementById('footerPhone').textContent = '📞 ' + (s.phone||'');
  document.getElementById('footerHours').textContent = '🕐 ' + (s.hours||'Mon-Sat: 9AM – 9PM');
}

function changePassword() {
  const old = document.getElementById('oldPass').value;
  const nw = document.getElementById('newPass').value;
  if(old !== state.password) { showToast('❌ Purana password galat hai!'); return; }
  if(!nw) { showToast('❌ Naya password likhein!'); return; }
  state.password = nw;
  saveState();
  document.getElementById('oldPass').value='';
  document.getElementById('newPass').value='';
  showToast('✅ Password change ho gaya!');
}

// ===== INIT =====
loadState();
renderProducts();
updateLocation();
renderSizesCheck();
</script>
</body>
</html>
