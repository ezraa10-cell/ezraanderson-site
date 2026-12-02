(function(){
  "use strict";
  var r = new URLSearchParams(location.search).get("reason");
  if(r !== "age" && r !== "pay") return;   // whitelist
  var v = document.querySelector('[data-reason="'+r+'"]'), d = document.querySelector('[data-reason="default"]');
  if(v && d){ v.hidden = false; d.hidden = true; }
})();
