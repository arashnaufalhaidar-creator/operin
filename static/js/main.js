/**
 * main.js — Interaksi global Operin:
 * - Navbar transisi full-width -> pill saat scroll (PRD 8.4)
 * - Dropdown notifikasi desktop + redirect langsung di mobile (PRD 3.18.e)
 * - Toast notifikasi & auto-hide flash messages
 * - Modal open/close & pelaporan keamanan global
 * - Toggle Wishlist & Tambah/Hapus Keranjang via AJAX + update badge langsung
 * - Galeri thumbnail Detail Produk & hitung ulang subtotal Keranjang
 */

window.Operin = {
  showToast(message, type = "info") {
    const container = document.getElementById("toastContainer");
    if (!container) return;
    const icon =
      type === "success"
        ? "ph-check-circle"
        : type === "error"
        ? "ph-warning-circle"
        : "ph-info";
    const toast = document.createElement("div");
    toast.className = `toast toast-${type}`;
    toast.innerHTML = `<i class="ph ${icon}"></i><span>${message}</span>`;
    container.appendChild(toast);
    setTimeout(() => {
      toast.style.opacity = "0";
      toast.style.transition = "opacity 0.25s ease";
      setTimeout(() => toast.remove(), 260);
    }, 3400);
  },

  formatRupiah(num) {
    const value = parseInt(num || 0, 10);
    return "Rp" + value.toLocaleString("id-ID");
  },

  openModal(modalId) {
    const el = document.getElementById(modalId);
    if (el) el.classList.add("open");
  },

  closeModal(modalId) {
    const el = document.getElementById(modalId);
    if (el) el.classList.remove("open");
  },

  updateBadge(badgeId, count) {
    const badge = document.getElementById(badgeId);
    if (!badge) return;
    badge.textContent = count;
    badge.style.display = count > 0 ? "inline-flex" : "none";
  },
};

document.addEventListener("DOMContentLoaded", () => {
  // 1. Auto-hide flash toasts dari server
  document.querySelectorAll("#toastContainer .toast").forEach((toast) => {
    setTimeout(() => {
      toast.style.opacity = "0";
      toast.style.transition = "opacity 0.25s ease";
      setTimeout(() => toast.remove(), 260);
    }, 3800);
  });

  // 2. Navbar full-width -> pill saat halaman discroll (PRD 8.4)
  const navWrapper = document.getElementById("mainNavbarWrapper");
  if (navWrapper) {
    const onScroll = () => {
      if (window.scrollY > 24) {
        navWrapper.classList.add("scrolled");
      } else {
        navWrapper.classList.remove("scrolled");
      }
    };
    window.addEventListener("scroll", onScroll, { passive: true });
    onScroll();
  }

  // 3. Notifikasi Dropdown (Desktop) vs Navigasi Langsung (Mobile <= 768px)
  const bellBtn = document.getElementById("notifBellBtn");
  const notifDropdown = document.getElementById("notifDropdown");
  if (bellBtn && notifDropdown) {
    bellBtn.addEventListener("click", (e) => {
      e.stopPropagation();
      if (window.innerWidth <= 768) {
        window.location.href = bellBtn.dataset.mobileHref || "/notifikasi";
        return;
      }
      notifDropdown.classList.toggle("open");
    });

    document.addEventListener("click", (e) => {
      if (!notifDropdown.contains(e.target) && e.target !== bellBtn) {
        notifDropdown.classList.remove("open");
      }
    });
  }

  // Tandai semua dibaca dari dropdown desktop
  const dropdownMarkRead = document.getElementById("dropdownMarkAllRead");
  if (dropdownMarkRead) {
    dropdownMarkRead.addEventListener("click", async () => {
      const res = await fetch("/api/notifications/read-all", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
      });
      if (res.ok) {
        Operin.updateBadge("navNotifBadge", 0);
        document.querySelectorAll(".notif-dropdown-item.unread").forEach((el) => el.classList.remove("unread"));
        dropdownMarkRead.remove();
        Operin.showToast("Semua notifikasi ditandai sudah dibaca.", "success");
      }
    });
  }

  // 4. Modal Open / Close Triggers
  document.addEventListener("click", (e) => {
    const openBtn = e.target.closest("[data-open-modal]");
    if (openBtn) {
      Operin.openModal(openBtn.dataset.openModal);
      return;
    }

    const closeBtn = e.target.closest("[data-close-modal]");
    if (closeBtn) {
      Operin.closeModal(closeBtn.dataset.closeModal);
      return;
    }

    if (e.target.classList.contains("modal-backdrop")) {
      e.target.classList.remove("open");
    }
  });

  // 5. Modal Pelaporan Keamanan Global (PRD 4.2 Bantuan & Keamanan)
  document.addEventListener("click", (e) => {
    const repBtn = e.target.closest("[data-open-report]");
    if (!repBtn) return;
    document.getElementById("reportTargetType").value = repBtn.dataset.openReport || "Umum";
    document.getElementById("reportTargetLabel").value = repBtn.dataset.reportLabel || "Aktivitas Mencurigakan";
    document.getElementById("reportTargetDesc").textContent =
      `Target laporan: ${repBtn.dataset.reportLabel || "Aktivitas Mencurigakan"}`;
    Operin.openModal("modalReport");
  });

  const reportForm = document.getElementById("globalReportForm");
  if (reportForm) {
    reportForm.addEventListener("submit", async (e) => {
      e.preventDefault();
      const formData = new FormData(reportForm);
      const res = await fetch("/api/report", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(Object.fromEntries(formData.entries())),
      });
      const data = await res.json();
      if (res.status === 401 && data.redirect) {
        window.location.href = data.redirect;
        return;
      }
      if (data.ok) {
        Operin.closeModal("modalReport");
        reportForm.reset();
        Operin.showToast(data.message, "success");
      } else {
        Operin.showToast(data.error || "Gagal mengirim laporan.", "error");
      }
    });
  }

  // 6. Toggle Wishlist via AJAX di seluruh halaman
  document.addEventListener("click", async (e) => {
    const btn = e.target.closest("[data-wishlist-toggle]");
    if (!btn) return;
    e.preventDefault();
    const productId = btn.dataset.wishlistToggle;

    const res = await fetch("/api/wishlist/toggle", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ product_id: productId }),
    });
    const data = await res.json();
    if (res.status === 401 && data.redirect) {
      window.location.href = data.redirect;
      return;
    }
    if (!data.ok) {
      Operin.showToast(data.error || "Gagal memperbarui Wishlist.", "error");
      return;
    }

    Operin.updateBadge("navWishlistBadge", data.count);
    Operin.showToast(data.message, data.in_wishlist ? "success" : "info");

    // Jika di halaman Wishlist dan dihapus, hilangkan kartunya
    if (!data.in_wishlist && btn.dataset.removeCard === "true") {
      const card = document.querySelector(`[data-wishlist-card="${productId}"]`);
      if (card) card.remove();
      if (data.count === 0) window.location.reload();
      return;
    }

    // Perbarui seluruh ikon hati untuk produk yang sama di halaman
    document.querySelectorAll(`[data-wishlist-toggle="${productId}"]`).forEach((el) => {
      el.classList.toggle("active", data.in_wishlist);
      const icon = el.querySelector("i");
      if (icon) {
        icon.className = data.in_wishlist ? "ph ph-heart-fill" : "ph ph-heart";
      }
    });
  });

  // 7. Tambah ke Keranjang via AJAX
  document.addEventListener("click", async (e) => {
    const btn = e.target.closest("[data-add-cart]");
    if (!btn) return;
    const productId = btn.dataset.addCart;

    const res = await fetch("/api/cart/add", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ product_id: productId }),
    });
    const data = await res.json();
    if (res.status === 401 && data.redirect) {
      window.location.href = data.redirect;
      return;
    }
    if (data.ok) {
      Operin.updateBadge("navCartBadge", data.count);
      Operin.showToast(data.message, "success");
    } else {
      Operin.showToast(data.error || "Gagal menambah ke Keranjang.", "error");
    }
  });

  // 8. Hapus barang dari Keranjang + hitung ulang ringkasan belanja
  const recalcCartSummary = () => {
    const checks = document.querySelectorAll(".cart-item-checkbox");
    if (!checks.length) return;
    let total = 0;
    let selected = 0;
    checks.forEach((cb) => {
      if (cb.checked) {
        selected += 1;
        total += parseInt(cb.dataset.price || "0", 10);
      }
    });
    const countEl = document.getElementById("cartSelectedCount");
    const subEl = document.getElementById("cartSubtotal");
    const totalEl = document.getElementById("cartTotal");
    if (countEl) countEl.textContent = `${selected} barang`;
    if (subEl) subEl.textContent = Operin.formatRupiah(total);
    if (totalEl) totalEl.textContent = Operin.formatRupiah(total);
  };

  document.querySelectorAll(".cart-item-checkbox").forEach((cb) => {
    cb.addEventListener("change", recalcCartSummary);
  });

  document.addEventListener("click", async (e) => {
    const btn = e.target.closest("[data-remove-cart]");
    if (!btn) return;
    const productId = btn.dataset.removeCart;
    const res = await fetch(`/keranjang/hapus/${productId}`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
    });
    const data = await res.json();
    if (data.ok) {
      const row = document.querySelector(`[data-cart-row="${productId}"]`);
      if (row) row.remove();
      Operin.updateBadge("navCartBadge", data.count);
      Operin.showToast("Barang dihapus dari Keranjang.", "info");
      if (data.count === 0) {
        window.location.reload();
      } else {
        recalcCartSummary();
      }
    }
  });

  // 9. Galeri Foto pada Detail Produk
  const mainPhoto = document.getElementById("mainProductPhoto");
  if (mainPhoto) {
    document.querySelectorAll("[data-gallery-src]").forEach((thumbBtn) => {
      thumbBtn.addEventListener("click", () => {
        mainPhoto.src = thumbBtn.dataset.gallerySrc;
        document.querySelectorAll("[data-gallery-src]").forEach((b) => b.classList.remove("active"));
        thumbBtn.classList.add("active");
      });
    });
  }
});
