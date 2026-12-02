/* /booked/: show the call time from Calendly's redirect params (whitelisted, escaped via textContent). */
(function(){
  "use strict";
  var q = new URLSearchParams(location.search);
  var name = (q.get("invitee_first_name") || "").replace(/[^\p{L}\p{M}' .-]/gu,"").slice(0,40);
  var start = q.get("event_start_time"), end = q.get("event_end_time");
  var when = document.getElementById("when"), hi = document.getElementById("hi"), add = document.getElementById("add-cal");
  var iso = /^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}(:\d{2}(\.\d+)?)?(Z|[+-]\d{2}:?\d{2})$/;
  if(name) hi.textContent = "Thanks, " + name + ".";
  if(start && iso.test(start)){
    var s = new Date(start), e = (end && iso.test(end)) ? new Date(end) : new Date(s.getTime() + 10*60000);
    if(!isNaN(s)){
      when.textContent = new Intl.DateTimeFormat(undefined,{weekday:"short",month:"short",day:"numeric",hour:"numeric",minute:"2-digit",timeZoneName:"short"}).format(s);
      var f = function(d){ return d.toISOString().replace(/[-:]/g,"").replace(/\.\d{3}/,""); };
      var ics = ["BEGIN:VCALENDAR","VERSION:2.0","PRODID:-//ezraanderson.org//booked//EN","BEGIN:VEVENT","UID:"+f(s)+"@ezraanderson.org","DTSTAMP:"+f(new Date()),"DTSTART:"+f(s),"DTEND:"+f(e),
        "SUMMARY:Intro call with Ezra Anderson-Wyche","DESCRIPTION:Ezra will call you at the number you gave when you booked.","END:VEVENT","END:VCALENDAR"].join("\r\n");
      add.href = URL.createObjectURL(new Blob([ics],{type:"text/calendar"}));
      add.hidden = false;
    }
  }
  if(window.track && start) track("booking_confirmed",{page:"booked"});
})();
