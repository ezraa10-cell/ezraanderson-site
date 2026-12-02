/* /book/: two questions, then the Calendly inline embed (loaded only after qualifying). */
(function(){
  "use strict";
  var CAL = "https://calendly.com/ezraa10/recruiting-intro-call";
  var THEME = "hide_gdpr_banner=1&background_color=0d1410&text_color=f1eee4&primary_color=c7ad70";
  var form = document.getElementById("qualify"), cal = document.getElementById("cal"), box = document.getElementById("cal-box");
  var note = document.getElementById("q-note"), fallback = document.getElementById("cal-fallback"), loading = document.getElementById("cal-loading");
  var heading = document.getElementById("cal-heading"), tz = document.getElementById("tz"), done = document.getElementById("booked-panel");
  var store = {get:function(k){try{return sessionStorage.getItem(k);}catch(e){return null;}}, set:function(k,v){try{sessionStorage.setItem(k,v);}catch(e){}}};
  var reduce = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
  var loaded = false, failTimer = null, calendarTracked = false;
  function onIframeReady(){
    if(loading) loading.hidden = true;
    if(failTimer){ clearTimeout(failTimer); failTimer = null; }
    if(fallback) fallback.hidden = true;
    if(!calendarTracked){ calendarTracked = true; track("calendar_loaded"); }
  }
  try{ tz.textContent = Intl.DateTimeFormat().resolvedOptions().timeZone.replace(/_/g," "); }catch(e){}
  function utm(){ var u={}; try{ u = JSON.parse(store.get("ea_utm")||"{}"); }catch(e){} var q=new URLSearchParams(location.search);
    ["utm_source","utm_medium","utm_campaign","utm_content","utm_term","ref"].forEach(function(k){ if(q.get(k)) u[k]=q.get(k).slice(0,100); }); return u; }
  function val(n){ var c = form.querySelector('input[name="'+n+'"]:checked'); return c ? c.value : null; }
  function answerText(v){ return v === "questions" ? "I have questions" : (v === "yes" ? "Yes" : "No"); }
  function evaluate(fromUser){
    var a = val("q1"), b = val("q2");
    if(a === "no"){ track("qualify_fail",{reason:"age"}); location.href = "/stay-in-touch/?reason=age"; return; }
    if(b === "no"){ track("qualify_fail",{reason:"pay"}); location.href = "/stay-in-touch/?reason=pay"; return; }
    note.hidden = b !== "questions";
    if(a === "yes" && (b === "yes" || b === "questions")){
      if(cal.hidden){ track("qualify_pass"); }
      cal.hidden = false;
      document.getElementById("step-label").textContent = "Step 2 of 2: Pick a time";
      if(fromUser){ cal.scrollIntoView({behavior: reduce ? "auto" : "smooth", block:"start"}); heading.focus({preventScroll:true}); }
      loadCalendly(b);
    }
  }
  function loadCalendly(b){
    if(loaded) return; loaded = true;
    var u = utm();
    var src = u.utm_source || u.ref || "direct";
    var opts = { url: CAL + "?" + THEME, parentElement: box,
      prefill: { customAnswers: { a1: "Screening: 18+ = Yes; Commission OK = " + answerText(b) + "; Source = " + src } },
      utm: {} };
    var map = {utmSource:u.utm_source, utmMedium:u.utm_medium, utmCampaign:u.utm_campaign, utmContent:u.utm_content || u.ref, utmTerm:u.utm_term};
    Object.keys(map).forEach(function(k){ if(map[k]) opts.utm[k] = map[k]; });
    if(box.querySelector("iframe")) onIframeReady();
    else if("MutationObserver" in window){
      var obs = new MutationObserver(function(){ if(box.querySelector("iframe")){ onIframeReady(); obs.disconnect(); } });
      obs.observe(box, {childList:true, subtree:true});
    }else{
      var poll = setInterval(function(){ if(box.querySelector("iframe")){ onIframeReady(); clearInterval(poll); } }, 250);
      setTimeout(function(){ clearInterval(poll); }, 8000);
    }
    failTimer = setTimeout(function(){ if(!box.querySelector("iframe")){ fallback.hidden = false; loading.textContent = "The calendar is slow to load."; } }, 8000);
    var s = document.createElement("script");
    s.src = "https://assets.calendly.com/assets/external/widget.js"; s.async = true;
    s.onload = function(){ try{ window.Calendly.initInlineWidget(opts); }catch(e){ fallback.hidden = false; } };
    s.onerror = function(){ fallback.hidden = false; loading.textContent = "The calendar didn't load."; };
    document.head.appendChild(s);
  }
  window.addEventListener("message", function(e){
    if(e.origin !== "https://calendly.com" || !e.data || typeof e.data.event !== "string") return;
    var ev = e.data.event;
    if(ev === "calendly.event_type_viewed"){ onIframeReady(); }
    if(ev === "calendly.date_and_time_selected"){ track("calendar_slot_selected"); }
    if(ev === "calendly.event_scheduled"){
      track("booking_confirmed");
      heading.textContent = "You're booked.";
      document.querySelector("h1").textContent = "You're booked.";
      done.hidden = false;
      try{ history.pushState({}, "", "/booked/"); }catch(err){}
    }
  });
  form.addEventListener("change", function(e){
    if(e.target.name){ store.set("ea_"+e.target.name, e.target.value); track("qualify_answer",{question:e.target.name, answer:e.target.value}); }
    evaluate(true);
  });
  // Restore answers on refresh / back.
  ["q1","q2"].forEach(function(n){ var v = store.get("ea_"+n); if(v){ var el = form.querySelector('input[name="'+n+'"][value="'+v+'"]'); if(el) el.checked = true; } });
  if(val("q1") === "yes" && val("q2") && val("q2") !== "no") evaluate(false);
  window.addEventListener("pageshow", function(){ if(val("q1") === "no" || val("q2") === "no"){ form.reset(); store.set("ea_q1",""); store.set("ea_q2",""); } });
})();
