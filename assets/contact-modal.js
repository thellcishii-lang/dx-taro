/* 全国版シリーズ共通：問い合わせモーダル（その場送信・自動で閉じる） */
(function () {
  var modal = document.getElementById("dxContactModal");
  if (!modal) return;
  var form = document.getElementById("dxContactForm");
  var done = document.getElementById("dxContactDone");
  var err = document.getElementById("dxContactErr");
  var source = modal.getAttribute("data-contact-source") || "dx-taro";
  /* generate_lead の contact_source は入口ごとに分けられる（未指定なら source と同じ） */
  var leadSource = modal.getAttribute("data-contact-lead-source") || source;
  var store = modal.getAttribute("data-contact-store") || document.title;
  var msgRequired = modal.getAttribute("data-msg-required") ||
    "お名前・メールアドレス・メッセージを入力してください。";
  var msgFailed = modal.getAttribute("data-msg-failed") ||
    "送信に失敗しました。時間をおいてもう一度お試しください。";
  var msgHead = modal.getAttribute("data-msg-head");
  var closeTimer = null;
  var lastOpener = null;

  function openModal(opener) {
    lastOpener = opener || null;
    if (closeTimer) { clearTimeout(closeTimer); closeTimer = null; }
    form.style.display = "";
    done.style.display = "none";
    err.style.display = "none";
    modal.classList.add("open");
    modal.setAttribute("aria-hidden", "false");
    document.body.style.overflow = "hidden";
    var first = form.elements.name;
    if (first) first.focus();
  }
  function closeModal() {
    if (closeTimer) { clearTimeout(closeTimer); closeTimer = null; }
    modal.classList.remove("open");
    modal.setAttribute("aria-hidden", "true");
    document.body.style.overflow = "";
    if (lastOpener) lastOpener.focus();
  }

  document.addEventListener("click", function (e) {
    var btn = e.target.closest ? e.target.closest("[data-open-contact]") : null;
    if (btn) openModal(btn);
  });
  modal.querySelectorAll("[data-close-contact]").forEach(function (btn) {
    btn.addEventListener("click", closeModal);
  });
  modal.addEventListener("click", function (e) { if (e.target === modal) closeModal(); });
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && modal.classList.contains("open")) closeModal();
  });

  function postContact(payload) {
    return fetch("https://dx-taro.web.app/api/v1/public/site-contact", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload)
    }).then(function (res) {
      return res.json().catch(function () { return {}; }).then(function (data) {
        return { ok: res.ok, status: res.status, data: data };
      });
    });
  }

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    var name = form.elements.name.value.trim();
    var email = form.elements.email.value.trim();
    var kind = form.elements.kind ? form.elements.kind.value : "";
    var message = form.elements.message.value.trim();
    var website = form.elements.website ? form.elements.website.value : "";
    if (!name || !/.+@.+\..+/.test(email) || !message) {
      err.textContent = msgRequired;
      err.style.display = "block";
      return;
    }
    err.style.display = "none";
    var btn = form.querySelector('button[type="submit"]');
    if (btn) btn.disabled = true;
    var head = msgHead
      ? msgHead.replace("{store}", store).replace("{kind}", kind)
          .replace("{title}", document.title).replace("{url}", location.href)
      : "【" + store + "へのお問い合わせ】\n種類：" + kind +
        "\nページ：" + document.title + "\nURL：" + location.href + "\n\n";
    var payload = {
      source: source,
      name: name,
      email: email,
      message: head + message,
      website: website
    };
    postContact(payload).then(function (r) {
      /* builder側デプロイ前は新しいsourceが弾かれるため、その場合だけ
         既存sourceで送り直す（本文にシリーズ名とURLが入っている）。 */
      var messages = (r.data && r.data.messages) || [];
      var unknownSource = r.status === 422 && messages.join(" ").indexOf("送信元") >= 0;
      if (unknownSource && source !== "dx-taro") {
        var retry = Object.assign({}, payload, { source: "dx-taro" });
        return postContact(retry);
      }
      return r;
    }).then(function (r) {
      if (!r.ok) throw new Error("send failed");
      window.dataLayer = window.dataLayer || [];
      window.dataLayer.push({ event: "generate_lead", contact_source: leadSource });
      form.reset();
      form.style.display = "none";
      done.style.display = "block";
      closeTimer = setTimeout(closeModal, 2600);
    }).catch(function () {
      err.textContent = msgFailed;
      err.style.display = "block";
    }).then(function () {
      if (btn) btn.disabled = false;
    });
  });
})();
