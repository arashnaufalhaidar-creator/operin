/**
 * chat.js — Interaksi halaman Chat (PRD 3.7):
 * - Pencarian percakapan berdasarkan nama / produk
 * - Filter percakapan Semua / Beli / Jual
 * - Kirim pesan via AJAX ke SQLite dan perbarui tampilan instan
 */

document.addEventListener("DOMContentLoaded", () => {
  const searchInput = document.getElementById("chatSearchInput");
  const filterBtns = document.querySelectorAll("[data-chat-filter]");
  const convItems = document.querySelectorAll(".chat-conv-item");
  const sendForm = document.getElementById("chatSendForm");
  const msgInput = document.getElementById("chatMessageInput");
  const msgContainer = document.getElementById("chatMessagesContainer");

  let activeRoleFilter = "all";

  // Scroll pesan ke bagian paling bawah saat halaman dibuka
  if (msgContainer) {
    msgContainer.scrollTop = msgContainer.scrollHeight;
  }

  const applyChatFilter = () => {
    const q = (searchInput ? searchInput.value : "").trim().toLowerCase();
    convItems.forEach((item) => {
      const roleMatch = activeRoleFilter === "all" || item.dataset.convRole === activeRoleFilter;
      const textMatch = !q || (item.dataset.convSearch || "").includes(q);
      item.style.display = roleMatch && textMatch ? "flex" : "none";
    });
  };

  if (searchInput) {
    searchInput.addEventListener("input", applyChatFilter);
  }

  filterBtns.forEach((btn) => {
    btn.addEventListener("click", () => {
      activeRoleFilter = btn.dataset.chatFilter;
      filterBtns.forEach((b) => b.classList.remove("active"));
      btn.classList.add("active");
      applyChatFilter();
    });
  });

  // Pengiriman pesan AJAX
  if (sendForm && msgInput && msgContainer) {
    sendForm.addEventListener("submit", async (e) => {
      e.preventDefault();
      const body = msgInput.value.trim();
      if (!body) return;

      const convId = sendForm.dataset.convId;
      msgInput.disabled = true;

      try {
        const res = await fetch(`/api/chat/${convId}/messages`, {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ body }),
        });
        const data = await res.json();
        if (data.ok && data.message) {
          const bubble = document.createElement("div");
          bubble.className = "chat-bubble chat-bubble-out";
          const textSpan = document.createElement("span");
          textSpan.textContent = data.message.body;
          const timeSpan = document.createElement("span");
          timeSpan.className = "chat-bubble-time";
          timeSpan.textContent = data.message.sent_time;
          bubble.appendChild(textSpan);
          bubble.appendChild(timeSpan);

          msgContainer.appendChild(bubble);
          msgContainer.scrollTop = msgContainer.scrollHeight;

          // Perbarui cuplikan pesan terakhir pada daftar kiri
          const snippetEl = document.querySelector(`[data-conv-snippet="${convId}"]`);
          const timeEl = document.querySelector(`[data-conv-time="${convId}"]`);
          if (snippetEl) snippetEl.textContent = `Kamu: ${data.message.body}`;
          if (timeEl) timeEl.textContent = data.message.sent_time;

          msgInput.value = "";
        } else {
          Operin.showToast(data.error || "Gagal mengirim pesan.", "error");
        }
      } catch (err) {
        Operin.showToast("Terjadi gangguan koneksi saat mengirim pesan.", "error");
      } finally {
        msgInput.disabled = false;
        msgInput.focus();
      }
    });
  }
});
