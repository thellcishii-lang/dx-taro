
(function(){
  var form=document.getElementById("contactForm"),modal=document.getElementById("contactModal");
  if(!form||!modal)return;
  var closeBtn=document.getElementById("contactClose"),timer=null;
  function open(){modal.hidden=false;modal.classList.add("open");}
  function close(){modal.classList.remove("open");modal.hidden=true;if(timer)clearTimeout(timer);}
  Array.prototype.forEach.call(document.querySelectorAll("[data-contact-open]"),function(b){b.addEventListener("click",open);});
  if(closeBtn)closeBtn.addEventListener("click",close);
  modal.addEventListener("click",function(e){if(e.target===modal)close();});
  document.addEventListener("keydown",function(e){if(e.key==="Escape"&&modal.classList.contains("open"))close();});
  form.addEventListener("submit",function(e){
    e.preventDefault();
    var status=document.getElementById("contactStatus"),btn=form.querySelector('button[type="submit"]');
    var payload={source:"builder",name:form.elements.name.value.trim(),email:form.elements.email.value.trim(),
      message:form.elements.message.value.trim(),website:form.elements.website?form.elements.website.value:""};
    if(btn)btn.disabled=true;
    if(status)status.textContent="送信しています…";
    fetch("https://dx-taro.web.app/api/v1/public/site-contact",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(payload)})
    .then(function(res){return res.json().catch(function(){return{};}).then(function(data){
      if(!res.ok)throw new Error((data.messages&&data.messages[0])||data.message||"送信に失敗しました。時間をおいてもう一度お試しください。");
      form.reset();
      window.dataLayer=window.dataLayer||[];window.dataLayer.push({event:"generate_lead",contact_source:"features"});
      if(status)status.textContent="送信しました。ありがとうございます。返信はメールでお送りします。";
      timer=setTimeout(close,1800);
    });})
    .catch(function(err){if(status)status.textContent=err.message||"送信に失敗しました。時間をおいてもう一度お試しください。";})
    .then(function(){if(btn)btn.disabled=false;});
  });
})();
