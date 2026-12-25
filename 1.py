<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="CT scanner sales, purchase, installation and technical service. Contact our team for equipment enquiries.">
  <title>CTCare Systems | CT Equipment & Service</title>
  <style>
    :root {
      --ink: #102a43;
      --muted: #5f7182;
      --teal: #087e83;
      --teal-dark: #05666b;
      --mint: #e9f6f4;
      --line: #dce7e9;
      --paper: #f8fbfb;
      --white: #fff;
      --orange: #ef9b55;
      --shadow: 0 18px 55px rgba(16, 42, 67, .09);
      font-family: Inter, ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
    }
    * { box-sizing: border-box; }
    html { scroll-behavior: smooth; }
    body { margin: 0; color: var(--ink); background: var(--white); line-height: 1.6; }
    a { color: inherit; text-decoration: none; }
    button, input, select, textarea { font: inherit; }
    .wrap { width: min(1160px, calc(100% - 40px)); margin-inline: auto; }
    .topline { background: var(--ink); color: #d8e7ec; font-size: .84rem; }
    .topline .wrap { min-height: 38px; display: flex; align-items: center; justify-content: space-between; gap: 18px; }
    .topline strong { color: white; font-weight: 600; }
    header { position: sticky; top: 0; z-index: 10; background: rgba(255,255,255,.95); backdrop-filter: blur(12px); border-bottom: 1px solid rgba(220,231,233,.85); }
    .nav { height: 76px; display: flex; align-items: center; justify-content: space-between; gap: 24px; }
    .brand { display: inline-flex; align-items: center; gap: 11px; font-weight: 800; letter-spacing: -.04em; font-size: 1.15rem; }
    .brand-mark { width: 40px; height: 40px; display: grid; place-items: center; color: white; background: var(--teal); border-radius: 13px; }
    .brand-mark svg { width: 25px; }
    .brand small { display: block; color: var(--muted); font-size: .64rem; letter-spacing: .12em; text-transform: uppercase; font-weight: 700; }
    .links { display: flex; align-items: center; gap: 28px; color: #40576a; font-size: .92rem; font-weight: 600; }
    .links a:hover { color: var(--teal); }
    .btn { display: inline-flex; align-items: center; justify-content: center; gap: 9px; border: 0; border-radius: 9px; padding: 13px 19px; background: var(--teal); color: white; font-weight: 700; cursor: pointer; transition: .2s ease; }
    .btn:hover { background: var(--teal-dark); transform: translateY(-1px); }
    .btn.light { color: var(--teal-dark); background: white; border: 1px solid var(--line); }
    .btn.light:hover { background: var(--mint); }
    .hero { overflow: hidden; background: linear-gradient(110deg, #f2f9f8 0%, #f7fbfc 56%, #e5f4f2 100%); }
    .hero-grid { min-height: 570px; display: grid; grid-template-columns: 1.04fr .96fr; align-items: center; gap: 35px; padding-block: 68px; }
    .eyebrow { display: inline-flex; align-items: center; gap: 8px; color: var(--teal); text-transform: uppercase; letter-spacing: .14em; font-size: .75rem; font-weight: 800; }
    .eyebrow:before { content: ""; width: 24px; height: 2px; background: var(--orange); }
    h1 { margin: 18px 0 18px; max-width: 630px; font-size: clamp(2.65rem, 5vw, 4.65rem); line-height: 1.04; letter-spacing: -.055em; }
    h1 em { color: var(--teal); font-style: normal; }
    .hero-copy { color: var(--muted); font-size: 1.1rem; max-width: 540px; margin: 0 0 28px; }
    .hero-actions { display: flex; flex-wrap: wrap; gap: 12px; }
    .trust-row { display: flex; gap: 22px; margin-top: 35px; color: #466071; font-size: .84rem; font-weight: 600; }
    .trust-row span { display: inline-flex; align-items: center; gap: 8px; }
    .check { width: 19px; height: 19px; border-radius: 50%; display: inline-grid; place-items: center; color: var(--teal); background: #d9efec; font-size: .75rem; }
    .scanner-scene { position: relative; min-height: 390px; display: grid; place-items: center; }
    .orb { position: absolute; width: 380px; height: 380px; border-radius: 50%; background: radial-gradient(circle at 45% 40%, #ffffff 0, #d5eeeb 64%, #badedb 100%); }
    .scanner { position: relative; z-index: 1; width: min(100%, 480px); filter: drop-shadow(0 27px 23px rgba(16,42,67,.17)); }
    .float-card { position: absolute; z-index: 2; display: flex; align-items: center; gap: 11px; padding: 13px 16px; border: 1px solid rgba(220,231,233,.9); border-radius: 13px; background: rgba(255,255,255,.94); box-shadow: var(--shadow); font-size: .85rem; font-weight: 700; }
    .float-card.one { top: 32px; right: 0; }
    .float-card.two { bottom: 33px; left: 0; }
    .float-icon { width: 35px; height: 35px; display: grid; place-items: center; border-radius: 10px; background: var(--mint); color: var(--teal); }
    .float-icon svg { width: 20px; }
    section { padding: 88px 0; }
    .section-head { max-width: 690px; margin-bottom: 38px; }
    h2 { margin: 12px 0; font-size: clamp(2rem, 3vw, 3rem); letter-spacing: -.045em; line-height: 1.12; }
    .section-head p, .muted { color: var(--muted); }
    .service-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 18px; }
    .service { padding: 28px; border: 1px solid var(--line); border-radius: 14px; background: white; transition: .2s ease; }
    .service:hover { transform: translateY(-4px); box-shadow: var(--shadow); border-color: #b4d8d6; }
    .service-icon { width: 50px; height: 50px; display: grid; place-items: center; border-radius: 13px; color: var(--teal); background: var(--mint); }
    .service-icon svg { width: 26px; }
    .service h3 { margin: 19px 0 8px; font-size: 1.16rem; }
    .service p { margin: 0; color: var(--muted); font-size: .94rem; }
    .service a { display: inline-block; margin-top: 19px; color: var(--teal); font-size: .9rem; font-weight: 750; }
    .equipment { background: var(--paper); }
    .equip-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 22px; }
    .products-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 18px; margin-top: 30px; }
    .product { overflow: hidden; border: 1px solid var(--line); border-radius: 15px; background: white; box-shadow: 0 8px 26px rgba(16,42,67,.045); }
    .product-photo { position: relative; height: 205px; display: grid; place-items: center; overflow: hidden; color: #8fb6b6; background: linear-gradient(135deg, #d9eeec, #eff6f6); }
    .product-photo:after { content: "ADD PRODUCT PHOTO"; position: absolute; bottom: 13px; left: 15px; color: #587780; font-size: .65rem; font-weight: 800; letter-spacing: .12em; }
    .product-photo svg { width: 180px; opacity: .8; }
    .product-body { padding: 21px; }
    .product-tag { display: inline-flex; padding: 4px 9px; border-radius: 20px; color: var(--teal-dark); background: var(--mint); font-size: .7rem; font-weight: 800; text-transform: uppercase; letter-spacing: .07em; }
    .product h3 { margin: 12px 0 6px; font-size: 1.14rem; }
    .product p { margin: 0; color: var(--muted); font-size: .87rem; }
    .specs { display: grid; gap: 8px; margin: 16px 0 18px; padding-top: 14px; border-top: 1px solid var(--line); font-size: .82rem; }
    .specs div { display: flex; justify-content: space-between; gap: 10px; }
    .specs span:first-child { color: var(--muted); }
    .specs span:last-child { text-align: right; font-weight: 700; }
    .product .btn { width: 100%; padding: 10px 13px; font-size: .88rem; }
    .equip-card { min-height: 245px; position: relative; overflow: hidden; display: flex; flex-direction: column; justify-content: space-between; padding: 28px; border-radius: 16px; color: white; background: linear-gradient(135deg, #10394a, #087e83); }
    .equip-card:nth-child(2) { background: linear-gradient(135deg, #27435b, #517f88); }
    .equip-card:after { content: "CT"; position: absolute; right: -10px; bottom: -65px; color: rgba(255,255,255,.09); font-size: 14rem; font-weight: 900; letter-spacing: -.1em; }
    .equip-card > * { position: relative; z-index: 1; }
    .equip-card h3 { max-width: 370px; margin: 10px 0; font-size: 1.75rem; letter-spacing: -.03em; line-height: 1.15; }
    .equip-card p { max-width: 400px; margin: 0; color: #d9eeee; }
    .equip-card a { align-self: flex-start; margin-top: 25px; border-bottom: 1px solid rgba(255,255,255,.65); font-weight: 700; }
    .process-grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 20px; counter-reset: step; }
    .step { border-top: 1px solid var(--line); padding-top: 20px; counter-increment: step; }
    .step:before { content: "0" counter(step); color: var(--teal); font-size: .8rem; letter-spacing: .12em; font-weight: 800; }
    .step h3 { margin: 12px 0 6px; font-size: 1.05rem; }
    .step p { color: var(--muted); font-size: .9rem; margin: 0; }
    .about { background: var(--mint); }
    .about-grid { display: grid; grid-template-columns: .9fr 1.1fr; gap: 65px; align-items: center; }
    .about-panel { min-height: 315px; display: grid; place-items: center; border-radius: 18px; background: linear-gradient(145deg, #0d4d5d, #118a87); color: white; position: relative; overflow: hidden; }
    .about-panel:before, .about-panel:after { content: ""; position: absolute; border: 1px solid rgba(255,255,255,.2); border-radius: 50%; width: 270px; height: 270px; }
    .about-panel:after { width: 370px; height: 370px; }
    .about-panel svg { position: relative; z-index: 1; width: 95px; opacity: .92; }
    .about-copy p { color: #43616b; }
    .about-list { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; margin-top: 24px; }
    .about-list span { font-size: .9rem; font-weight: 650; }
    .contact { background: var(--ink); color: white; }
    .contact-grid { display: grid; grid-template-columns: .9fr 1.1fr; gap: 55px; align-items: start; }
    .contact .eyebrow { color: #76d5cb; }
    .contact .section-head p { color: #c5d5df; }
    .contact-details { display: grid; gap: 15px; margin-top: 28px; color: #d5e2e9; }
    .contact-details a { text-decoration: underline; text-decoration-color: #648391; text-underline-offset: 4px; }
    form { padding: 28px; color: var(--ink); background: white; border-radius: 16px; }
    form h3 { margin: 0 0 18px; font-size: 1.25rem; }
    .form-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 14px; }
    label { display: grid; gap: 6px; font-size: .82rem; font-weight: 700; color: #3d5667; }
    label.full { grid-column: 1 / -1; }
    input, select, textarea { width: 100%; padding: 11px 12px; color: var(--ink); border: 1px solid #cfdde0; border-radius: 8px; outline: none; background: white; }
    input:focus, select:focus, textarea:focus { border-color: var(--teal); box-shadow: 0 0 0 3px rgba(8,126,131,.12); }
    textarea { min-height: 95px; resize: vertical; }
    form .btn { width: 100%; margin-top: 16px; }
    footer { padding: 22px 0; color: #b7c9d2; background: #0b1f31; font-size: .82rem; }
    footer .wrap { display: flex; justify-content: space-between; gap: 15px; }
    .mobile-menu { display: none; }
    @media (max-width: 850px) {
      .links { gap: 15px; font-size: .85rem; }
      .nav > .btn { padding: 11px 13px; }
      .hero-grid { grid-template-columns: 1fr  .85fr; gap: 10px; }
      .trust-row { flex-direction: column; gap: 9px; }
      .process-grid { grid-template-columns: repeat(2, 1fr); row-gap: 28px; }
      .about-grid, .contact-grid { gap: 32px; }
    }
    @media (max-width: 650px) {
      .wrap { width: min(100% - 30px, 520px); }
      .topline .wrap { justify-content: center; text-align: center; }
      .topline .hide-small { display: none; }
      .nav { height: 67px; }
      .links { display: none; }
      .nav > .btn { padding: 10px 12px; font-size: .83rem; }
      .hero-grid { grid-template-columns: 1fr; padding-block: 54px 30px; }
      h1 { font-size: clamp(2.6rem, 13vw, 3.7rem); }
      .hero-copy { font-size: 1rem; }
      .trust-row { flex-direction: row; flex-wrap: wrap; gap: 12px; }
      .scanner-scene { min-height: 300px; }
      .orb { width: 270px; height: 270px; }
      .scanner { width: min(100%, 380px); }
      .float-card.one { top: 12px; right: 0; }
      .float-card.two { bottom: 12px; left: 0; }
      section { padding: 65px 0; }
      .service-grid, .equip-grid, .about-grid, .contact-grid { grid-template-columns: 1fr; }
      .products-grid { grid-template-columns: 1fr; }
      .service-grid { gap: 12px; }
      .service { padding: 22px; }
      .equip-grid { gap: 14px; }
      .process-grid { gap: 25px 16px; }
      .about-panel { min-height: 240px; }
      .about-list { grid-template-columns: 1fr; }
      .contact-grid { gap: 25px; }
      form { padding: 21px; }
      .form-grid { grid-template-columns: 1fr; }
      label.full { grid-column: auto; }
      footer .wrap { flex-direction: column; }
    }
  </style>
</head>
<body>
  <!-- CUSTOMIZE: Replace CTCARE SYSTEMS, phone, email, service area, and company details before publishing. -->
  <div class="topline">
    <div class="wrap"><span><strong>CT equipment, support, and solutions</strong></span><span class="hide-small">Serving hospitals and diagnostic centres across [Your Service Area]</span></div>
  </div>
  <header>
    <div class="wrap nav">
      <a class="brand" href="#home" aria-label="CTCare Systems home">
        <span class="brand-mark"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 3a9 9 0 1 0 9 9"/><path d="M12 7a5 5 0 1 0 5 5"/><path d="M12 11v2l5 5"/><path d="M19 3v5h-5"/></svg></span>
        <span>CTCare Systems<small>Imaging equipment & service</small></span>
      </a>
      <nav class="links" aria-label="Main navigation"><a href="#services">Services</a><a href="#equipment">Equipment</a><a href="#about">About</a><a href="#contact">Contact</a></nav>
      <a class="btn" href="#contact">Request a callback <span aria-hidden="true">↗</span></a>
    </div>
  </header>

  <main>
    <section class="hero" id="home">
      <div class="wrap hero-grid">
        <div>
          <span class="eyebrow">CT imaging equipment specialists</span>
          <h1>Reliable CT solutions for <em>better care.</em></h1>
          <p class="hero-copy">Explore CT machine sales and purchase support, installation, maintenance, and technical service for hospitals and diagnostic centres.</p>
          <div class="hero-actions"><a class="btn" href="#contact">Discuss your requirement <span aria-hidden="true">→</span></a><a class="btn light" href="#services">Explore services</a></div>
          <div class="trust-row"><span><i class="check">✓</i> Sales & purchase assistance</span><span><i class="check">✓</i> Service support</span></div>
        </div>
        <div class="scanner-scene" aria-label="Illustration of a CT scanner">
          <div class="orb"></div>
          <svg class="scanner" viewBox="0 0 520 400" role="img" aria-label="Illustration of a CT scanner machine">
            <defs><linearGradient id="body" x1="0" x2="1" y1="0" y2="1"><stop stop-color="#fff"/><stop offset="1" stop-color="#cbdadd"/></linearGradient><linearGradient id="inner" x1="0" x2="1"><stop stop-color="#12384a"/><stop offset="1" stop-color="#315e6b"/></linearGradient><linearGradient id="bed" x1="0" x2="1"><stop stop-color="#e6eeee"/><stop offset="1" stop-color="#a9bec3"/></linearGradient></defs>
            <ellipse cx="260" cy="355" rx="195" ry="24" fill="#194758" opacity=".13"/>
            <path d="M100 87c0-28 23-51 51-51h194c28 0 51 23 51 51v205c0 19-15 34-34 34H134c-19 0-34-15-34-34V87Z" fill="url(#body)" stroke="#b7c9cc" stroke-width="3"/>
            <path d="M143 98c0-20 16-36 36-36h139c20 0 36 16 36 36v160c0 17-14 31-31 31H174c-17 0-31-14-31-31V98Z" fill="url(#inner)"/>
            <path d="M175 114c0-12 10-22 22-22h103c12 0 22 10 22 22v126c0 12-10 22-22 22H197c-12 0-22-10-22-22V114Z" fill="#e9f4f3"/>
            <path d="M193 124c0-8 7-15 15-15h80c8 0 15 7 15 15v104c0 8-7 15-15 15h-80c-8 0-15-7-15-15V124Z" fill="#d2e8e6"/>
            <path d="M76 260h368c13 0 23 10 23 23v13H53v-13c0-13 10-23 23-23Z" fill="url(#bed)" stroke="#94adb3" stroke-width="2"/>
            <path d="M83 296h354l-17 37H101l-18-37Z" fill="#d6e1e2" stroke="#aabdc0" stroke-width="2"/>
            <path d="M145 334h42v22h-42zm190 0h42v22h-42z" fill="#627f89"/>
            <rect x="373" y="95" width="13" height="76" rx="6" fill="#087e83" opacity=".8"/>
            <circle cx="379.5" cy="81" r="6" fill="#ef9b55"/>
            <path d="M221 140h54M221 154h54" stroke="#acd2cf" stroke-width="4" stroke-linecap="round"/>
          </svg>
          <div class="float-card one"><span class="float-icon"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 19V5m0 14h16M8 15l3-4 3 2 5-7"/></svg></span><span>Equipment solutions<br><small class="muted">Matched to your needs</small></span></div>
          <div class="float-card two"><span class="float-icon"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 22s8-4 8-11V5l-8-3-8 3v6c0 7 8 11 8 11Z"/><path d="m9 12 2 2 4-4"/></svg></span><span>Technical support<br><small class="muted">Ask about service coverage</small></span></div>
        </div>
      </div>
    </section>

    <section id="services">
      <div class="wrap">
        <div class="section-head"><span class="eyebrow">What we do</span><h2>Support across the CT equipment lifecycle</h2><p>From exploring a machine to arranging service, talk to one team about your imaging equipment needs.</p></div>
        <div class="service-grid">
          <article class="service"><div class="service-icon"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M3 21h18M5 21V7l7-4 7 4v14M9 21v-6h6v6M9 9h.01M15 9h.01"/></svg></div><h3>CT machine sales</h3><p>Discuss new or pre-owned CT systems and find an option that fits your site and requirements.</p><a href="#contact">Ask about available systems →</a></article>
          <article class="service"><div class="service-icon"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M3 7h18l-2 13H5L3 7Zm4 0 2-4h6l2 4M9 12h6"/><path d="M8 16h.01M16 16h.01"/></svg></div><h3>Purchase & trade-in</h3><p>Looking to sell or upgrade a CT machine? Share the system details for an initial discussion.</p><a href="#contact">Discuss selling a system →</a></article>
          <article class="service"><div class="service-icon"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M14.7 6.3a5 5 0 0 0-6.4 6.4L3 18l3 3 5.3-5.3a5 5 0 0 0 6.4-6.4L14 13l-3-3 3.7-3.7Z"/></svg></div><h3>Service & maintenance</h3><p>Enquire about installation, preventive maintenance, breakdown support, and technical service.</p><a href="#contact">Request service support →</a></article>
        </div>
      </div>
    </section>

    <section class="equipment" id="equipment">
      <div class="wrap">
        <div class="section-head"><span class="eyebrow">Equipment enquiries</span><h2>Tell us what your facility needs</h2><p>Share the system type, preferred configuration, or machine details. We’ll discuss availability and next steps with you.</p></div>
        <div class="equip-grid">
          <article class="equip-card"><div><span class="eyebrow" style="color:#9fe1da">For buyers</span><h3>Looking for a CT scanner?</h3><p>Tell us about your required configuration, budget range, and location.</p></div><a href="#contact" data-service="CT machine purchase">Enquire about a machine →</a></article>
          <article class="equip-card"><div><span class="eyebrow" style="color:#b7e5e0">For sellers</span><h3>Planning to sell or upgrade?</h3><p>Send the make, model, year, location, and current condition for a discussion.</p></div><a href="#contact" data-service="Sell or trade in a CT machine">Discuss your equipment →</a></article>
        </div>
      </div>
    </section>

    <section>
      <div class="wrap">
        <div class="section-head"><span class="eyebrow">Simple process</span><h2>From first enquiry to next steps</h2><p>We’ll understand the requirement and explain the options available for your site.</p></div>
        <div class="process-grid"><article class="step"><h3>Share your requirement</h3><p>Tell us if you want to buy, sell, or arrange service.</p></article><article class="step"><h3>Discuss the details</h3><p>We’ll ask about the machine, location, and timeline.</p></article><article class="step"><h3>Review the options</h3><p>We’ll discuss suitable possibilities and scope.</p></article><article class="step"><h3>Plan the next step</h3><p>Confirm the proposal, service scope, or inspection plan.</p></article></div>
      </div>
    </section>

    <section class="about" id="about">
      <div class="wrap about-grid">
        <div class="about-panel"><svg viewBox="0 0 100 100" fill="none" stroke="currentColor" stroke-width="3"><circle cx="50" cy="50" r="39"/><circle cx="50" cy="50" r="25"/><path d="M50 11v15m0 48v15M11 50h15m48 0h15M24 24l11 11m30 30 11 11m0-52L65 35m-30 30L24 76"/></svg></div>
        <div class="about-copy"><span class="eyebrow">About CTCare Systems</span><h2>Practical support for imaging teams</h2><p>We work with healthcare facilities to discuss CT machine sales, purchase requirements, and service support. Our goal is to make the process clear—from the first conversation through planning the next step.</p><p><strong>Replace this paragraph</strong> with your real company story, years of experience, service area, and the brands or models you support.</p><div class="about-list"><span>✓ Clear equipment discussions</span><span>✓ Service enquiries welcomed</span><span>✓ Support for buyers and sellers</span><span>✓ Local coverage: [Your Area]</span></div></div>
      </div>
    </section>

    <section class="contact" id="contact">
      <div class="wrap contact-grid">
        <div>
          <div class="section-head"><span class="eyebrow">Contact our team</span><h2>Let’s talk about your CT equipment needs</h2><p>Send an enquiry and our team can follow up. Add your real phone number and email before publishing this page.</p></div>
          <div class="contact-details"><div>☎ &nbsp; <a href="tel:+910000000000">+91 00000 00000</a> <span>(replace with your number)</span></div><div>✉ &nbsp; <a href="mailto:hello@example.com">hello@example.com</a> <span>(replace with your email)</span></div><div>⌖ &nbsp; [Your city / service area]</div></div>
        </div>
        <form id="enquiry-form">
          <h3>Send an enquiry</h3>
          <div class="form-grid">
            <label>Name<input name="name" autocomplete="name" required placeholder="Your name"></label>
            <label>Phone<input name="phone" autocomplete="tel" required placeholder="Your phone number"></label>
            <label>Email<input name="email" type="email" autocomplete="email" placeholder="you@example.com"></label>
            <label>I'm interested in<select name="interest"><option>CT machine purchase</option><option>Sell or trade in a CT machine</option><option>Service or maintenance</option><option>Other enquiry</option></select></label>
            <label class="full">How can we help?<textarea name="message" placeholder="Share the machine details, location, or service you need"></textarea></label>
          </div>
          <button class="btn" type="submit">Prepare enquiry <span aria-hidden="true">→</span></button>
          <p id="form-note" class="muted" style="font-size:.78rem;margin:10px 0 0">This demo opens an email draft. Replace the sample email address in the page code.</p>
        </form>
      </div>
    </section>
  </main>

  <footer><div class="wrap"><span>© <span id="year"></span> CTCare Systems. All rights reserved.</span><span>CT equipment sales · purchase · service</span></div></footer>
  <script>
    // CUSTOMIZE: Change this to your real business email address.
    const BUSINESS_EMAIL = "hello@example.com";
    document.getElementById("year").textContent = new Date().getFullYear();
    document.querySelectorAll('[data-service]').forEach(link => link.addEventListener('click', () => {
      const choice = document.querySelector('select[name="interest"]');
      if (choice) choice.value = link.dataset.service;
    }));
    document.getElementById("enquiry-form").addEventListener("submit", event => {
      event.preventDefault();
      const data = new FormData(event.currentTarget);
      const subject = encodeURIComponent(`CT equipment enquiry: ${data.get("interest")}`);
      const body = encodeURIComponent(`Name: ${data.get("name")}\nPhone: ${data.get("phone")}\nEmail: ${data.get("email")}\nInterest: ${data.get("interest")}\n\nMessage:\n${data.get("message")}`);
      window.location.href = `mailto:${BUSINESS_EMAIL}?subject=${subject}&body=${body}`;
    });
  </script>
</body>
</html>
