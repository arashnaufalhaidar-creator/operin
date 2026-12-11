/**
 * profil.js — Interaksi halaman Profil Pengguna dan FAQ:
 * - Accordion FAQ & pencarian pertanyaan langsung
 * - Pemberitahuan simulasi Ganti Password (PRD 3.12.b)
 * - Toggle Pengaturan yang tersimpan otomatis ke SQLite
 * - Modal Edit Barang Saya
 */

document.addEventListener("DOMContentLoaded", () => {
  // 1. Accordion FAQ (dipakai di Profil & halaman /faq)
  document.querySelectorAll(".faq-question").forEach((btn) => {
    btn.addEventListener("click", () => {
      const item = btn.closest(".faq-item");
      if (item) item.classList.toggle("open");
    });
  });

  // 2. Pencarian FAQ live
  const bindFaqSearch = (inputId) => {
    const input = document.getElementById(inputId);
    if (!input) return;
    input.addEventListener("input", () => {
      const q = input.value.trim().toLowerCase();
      document.querySelectorAll("[data-faq-group]").forEach((group) => {
        let visibleCount = 0;
        group.querySelectorAll(".faq-item").forEach((item) => {
          const match = !q || item.textContent.toLowerCase().includes(q);
          item.style.display = match ? "block" : "none";
          if (match) {
            visibleCount += 1;
            if (q) item.classList.add("open");
          }
        });
        group.style.display = visibleCount > 0 ? "block" : "none";
      });
    });
  };
  bindFaqSearch("profileFaqSearch");
  bindFaqSearch("faqSearchInput");

  // 3. Tombol Ganti Password (Simulasi sesuai PRD 3.12.b)
  const changePwBtn = document.getElementById("btnChangePasswordSim");
  if (changePwBtn) {
    changePwBtn.addEventListener("click", () => {
      Operin.showToast(
        "Pengubahan kata sandi mengikuti akun SSO UI dan akan tersedia pada integrasi SSO penuh.",
        "info"
      );
    });
  }

  // 4. Toggle Pengaturan tersimpan ke SQLite via AJAX
  document.querySelectorAll("[data-setting-toggle]").forEach((toggle) => {
    toggle.addEventListener("change", async () => {
      const field = toggle.dataset.settingToggle;
      const value = toggle.checked;
      const res = await fetch("/api/profil/pengaturan", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ field, value }),
      });
      if (res.ok) {
        Operin.showToast("Pengaturan berhasil disimpan.", "success");
      } else {
        Operin.showToast("Gagal menyimpan pengaturan.", "error");
      }
    });
  });

  // 5. Modal Edit Barang Saya
  document.addEventListener("click", (e) => {
    const btn = e.target.closest("[data-edit-product]");
    if (!btn) return;
    const form = document.getElementById("editProductForm");
    if (!form) return;
    form.action = `/profil/barang/${btn.dataset.editProduct}/edit`;
    document.getElementById("epTitle").value = btn.dataset.pTitle || "";
    document.getElementById("epPrice").value = btn.dataset.pPrice || "";
    document.getElementById("epCondition").value = btn.dataset.pCondition || "Seperti baru";
    document.getElementById("epLocation").value = btn.dataset.pLocation || "Fasilkom";
    document.getElementById("epDesc").value = btn.dataset.pDesc || "";
    Operin.openModal("modalEditProduct");
  });
});
