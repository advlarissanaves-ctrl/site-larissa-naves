/**
 * Larissa Naves Advocacia — Analytics & Traffic Engine
 * Gerencia Google Tag Manager, Google Ads, Meta Pixel e rastreamento de conversão de WhatsApp e UTMs.
 */

(function () {
  'use strict';

  // Configurações
  // GTM-KCW2QNRC: Google Ads. GTM-MPW4D3TV: Google Analytics 4 (G-K7N5FW4SLB), instalado em 06/12/2026.
  const GTM_IDS = ['GTM-KCW2QNRC', 'GTM-MPW4D3TV'];
  const GOOGLE_ADS_ID = 'AW-17960433898';
  const GOOGLE_ADS_CONVERSION_LABEL = 'AW-17960433898/YJcoCJ-T3MIdEOrxmfRC';
  const META_PIXEL_ID = '2181928012730955';

  // 1. Capturar e persistir UTMs e IDs de cliques (gclid, fbclid)
  function getQueryParams() {
    const params = {};
    const search = window.location.search.substring(1);
    if (!search) return params;
    search.split('&').forEach(function (part) {
      const item = part.split('=');
      if (item[0]) {
        params[decodeURIComponent(item[0])] = decodeURIComponent(item[1] || '');
      }
    });
    return params;
  }

  const queryParams = getQueryParams();
  ['utm_source', 'utm_medium', 'utm_campaign', 'utm_term', 'utm_content', 'gclid', 'fbclid'].forEach(function (param) {
    if (queryParams[param]) {
      try {
        sessionStorage.setItem('ln_' + param, queryParams[param]);
      } catch (e) {}
    }
  });

  // 2. Google Tag Manager
  GTM_IDS.forEach(function (GTM_ID) {
    (function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({'gtm.start':
    new Date().getTime(),event:'gtm.js'});var f=d.getElementsByTagName(s)[0],
    j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src=
    'https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);
    })(window,document,'script','dataLayer',GTM_ID);
  });

  // 3. Google Ads / gtag.js
  if (GOOGLE_ADS_ID) {
    window.dataLayer = window.dataLayer || [];
    function gtag(){ window.dataLayer.push(arguments); }
    window.gtag = gtag;
    gtag('js', new Date());
    gtag('config', GOOGLE_ADS_ID);

    const gascript = document.createElement('script');
    gascript.async = true;
    gascript.src = 'https://www.googletagmanager.com/gtag/js?id=' + GOOGLE_ADS_ID;
    document.head.appendChild(gascript);
  }

  // 4. Meta Pixel
  if (META_PIXEL_ID) {
    !function(f,b,e,v,n,t,s)
    {if(f.fbq)return;n=f.fbq=function(){n.callMethod?
    n.callMethod.apply(n,arguments):n.queue.push(arguments)};
    if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';
    n.queue=[];t=b.createElement(e);t.async=!0;
    t.src=v;s=b.getElementsByTagName(e)[0];
    s.parentNode.insertBefore(t,s)}(window, document,'script',
    'https://connect.facebook.net/en_US/fbevents.js');
    fbq('init', META_PIXEL_ID);
    fbq('track', 'PageView');
  }

  // 5. Interceptador de cliques no WhatsApp (disparo de conversões)
  function handleWhatsAppClick(e) {
    const target = e.target.closest('a[href*="wa.me"], a[href*="whatsapp.com"], a[href*="w.app"], #whatsapp-button, .whatsapp-float');
    if (!target) return;

    // Disparar conversão Google Ads (beacon: sobrevive à navegação para o WhatsApp)
    if (typeof window.gtag === 'function') {
      window.gtag('event', 'conversion', {
        'send_to': GOOGLE_ADS_CONVERSION_LABEL,
        'transport_type': 'beacon',
        'event_timeout': 2000,
        'event_callback': function () {}
      });
    }

    // Disparar conversão Meta Pixel (Lead / Contact)
    if (typeof window.fbq === 'function') {
      window.fbq('track', 'Contact');
    }

    // Disparar evento para o dataLayer do GTM
    if (window.dataLayer) {
      window.dataLayer.push({
        'event': 'whatsapp_conversion',
        'conversion_type': 'agendamento'
      });
    }

    // Captura de GCLID para Conversão Offline (Contrato Fechado)
    try {
      const gclid = sessionStorage.getItem('ln_gclid') || queryParams.gclid || '';
      if (gclid && target.tagName === 'A' && target.href && (target.href.includes('wa.me') || target.href.includes('w.app'))) {
        let ref = sessionStorage.getItem('ln_ref');
        if (!ref) {
          ref = Math.random().toString(36).substring(2, 6).toUpperCase();
          sessionStorage.setItem('ln_ref', ref);
        }
        const urlObj = new URL(target.href);
        const curText = urlObj.searchParams.get('text') || 'Olá, vim pelo site.';
        if (!curText.includes('[Ref:')) {
          urlObj.searchParams.set('text', curText + ' [Ref: ' + ref + ']');
          target.href = urlObj.toString();
        }
        const payload = JSON.stringify({
          ref: ref,
          gclid: gclid,
          page: window.location.pathname,
          utm_campaign: sessionStorage.getItem('ln_utm_campaign') || '',
          utm_term: sessionStorage.getItem('ln_utm_term') || ''
        });
        const endpoint = 'https://pennerserver2.tail69feb4.ts.net/monitor/api/google-ads/lead-click';
        if (navigator.sendBeacon) {
          navigator.sendBeacon(endpoint, new Blob([payload], { type: 'text/plain' }));
        } else {
          fetch(endpoint, { method: 'POST', body: payload, keepalive: true }).catch(function () {});
        }
      }
    } catch (err) {}
  }

  document.addEventListener('click', handleWhatsAppClick, true);

  // 6. Aviso de cookies (informativo; some depois de "Entendi")
  function mostrarAvisoCookies() {
    try { if (localStorage.getItem('ln_aviso_cookies')) return; } catch (e) { return; }
    var barra = document.createElement('div');
    barra.setAttribute('role', 'region');
    barra.setAttribute('aria-label', 'Aviso de cookies');
    barra.style.cssText = 'position:fixed;left:16px;bottom:16px;z-index:9999;max-width:420px;background:#2E1D17;color:#F6EFE7;' +
      'border-left:3px solid #BD8D57;padding:16px 18px;font:400 13px/1.5 Poppins,Arial,sans-serif;box-shadow:0 8px 24px rgba(0,0,0,.25)';
    barra.innerHTML = 'Este site usa cookies e ferramentas de medição do Google e da Meta para entender as visitas e medir os anúncios. ' +
      'Saiba mais na <a href="/privacidade.html" style="color:#D9B98C;text-decoration:underline">Política de privacidade</a>.' +
      '<br><button type="button" style="margin-top:10px;background:#B4442E;color:#fff;border:0;padding:8px 18px;font:500 12px Poppins,Arial,sans-serif;' +
      'letter-spacing:.08em;text-transform:uppercase;cursor:pointer">Entendi</button>';
    barra.querySelector('button').addEventListener('click', function () {
      try { localStorage.setItem('ln_aviso_cookies', '1'); } catch (e) {}
      barra.remove();
    });
    if (window.innerWidth < 600) { barra.style.right = '16px'; barra.style.bottom = '84px'; }
    document.body.appendChild(barra);
  }
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', mostrarAvisoCookies);
  } else {
    mostrarAvisoCookies();
  }

})();
