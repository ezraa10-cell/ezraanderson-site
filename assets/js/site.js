/* Shared site behavior. No third-party scripts. */
(function(){
  "use strict";
  // Analytics stub: events go to window.dataLayer. A GA4/Plausible tag can read them later (site.config.json "ga4").
  window.dataLayer = window.dataLayer || [];
  window.track = function(name, params){
    var e = Object.assign({event: name}, params || {});
    window.dataLayer.push(e);
  };
  // Keep utm_* / ref for the booking step.
  try{
    var q = new URLSearchParams(location.search), keep = {};
    ["utm_source","utm_medium","utm_campaign","utm_content","utm_term","ref"].forEach(function(k){ if(q.get(k)) keep[k]=q.get(k).slice(0,100); });
    if(Object.keys(keep).length) sessionStorage.setItem("ea_utm", JSON.stringify(keep));
  }catch(err){}
  document.addEventListener("click", function(ev){
    var a = ev.target.closest && ev.target.closest("[data-cta]");
    if(a) window.track("cta_click", {location: a.getAttribute("data-cta")});
  });
  document.querySelectorAll(".faq details").forEach(function(d){
    d.addEventListener("toggle", function(){ if(d.open) window.track("faq_open", {question: d.querySelector("summary").textContent.trim()}); });
  });
  var y = document.getElementById("year"); if(y) y.textContent = new Date().getFullYear();
  // Scroll reveal: 8px rise + fade, 280ms, 50ms stagger; below the fold only; skipped for reduced motion.
  try{
    if("IntersectionObserver" in window && !matchMedia("(prefers-reduced-motion: reduce)").matches){
      var sel = ".band .sec-head, .band .card, .steps li, .about-copy, .faq, .final .wrap > *";
      var els = [].slice.call(document.querySelectorAll(sel)).filter(function(e){ return e.getBoundingClientRect().top > innerHeight; });
      var io = new IntersectionObserver(function(es){ es.forEach(function(e){ if(e.isIntersecting){ e.target.classList.add("in"); io.unobserve(e.target); } }); }, {threshold:.15});
      els.forEach(function(e, i){ e.classList.add("reveal"); var sib = [].indexOf.call(e.parentNode.children, e); e.style.transitionDelay = Math.min(sib,3)*50 + "ms"; io.observe(e); });
    }
  }catch(err){}
  // Mobile sticky CTA: show after the hero CTA leaves view, hide while the final band is visible.
  var bar = document.querySelector(".sticky-cta"), hero = document.querySelector("[data-hero-cta]"), fin = document.querySelector(".final");
  if(bar && hero && "IntersectionObserver" in window){
    var heroOut = false, finIn = false;
    var upd = function(){ bar.classList.toggle("show", heroOut && !finIn); bar.setAttribute("aria-hidden", (heroOut && !finIn) ? "false" : "true"); bar.querySelector("a").tabIndex = (heroOut && !finIn) ? 0 : -1; };
    new IntersectionObserver(function(es){ es.forEach(function(e){ heroOut = !e.isIntersecting && e.boundingClientRect.top < 0; }); upd(); }).observe(hero);
    if(fin) new IntersectionObserver(function(es){ es.forEach(function(e){ finIn = e.isIntersecting; }); upd(); }).observe(fin);
    upd();
  }
})();
