/**
 * transaksi.js — Interaksi halaman Transaksi, Pembatalan, Pembayaran (QRIS/COD), & Penilaian:
 * - Modal Batalkan Pesanan (PRD 3.17)
 * - Pilihan metode pembayaran QRIS vs COD + hitung mundur 10 menit (PRD 3.10)
 * - Pemilih rating 1–5 bintang interaktif (PRD 3.11)
 */

document.addEventListener("DOMContentLoaded", () => {
  // 1. Modal Batalkan Pesanan
  const cancelForm = document.getElementById("cancelOrderForm");
  const cancelLabel = document.getElementById("cancelOrderProductLabel");

  document.addEventListener("click", (e) => {
    const btn = e.target.closest("[data-open-cancel]");
    if (!btn) return;
    const orderId = btn.dataset.openCancel;
    const productTitle = btn.dataset.cancelProduct || "";
    if (cancelForm) {
      cancelForm.action = `/transaksi/${orderId}/batal`;
    }
    if (cancelLabel) {
      cancelLabel.textContent = productTitle;
    }
    Operin.openModal("modalCancelOrder");
  });

  // 2. Pembayaran: Toggle QRIS vs COD + Countdown 10 menit
  const payOptions = document.querySelectorAll("[data-pay-option]");
  const qrisBox = document.getElementById("qrisInstruction");
  const codBox = document.getElementById("codInstruction");

  payOptions.forEach((opt) => {
    opt.addEventListener("click", () => {
      const method = opt.dataset.payOption;
      payOptions.forEach((o) => o.classList.remove("selected"));
      opt.classList.add("selected");
      const radio = opt.querySelector("input[type='radio']");
      if (radio) radio.checked = true;

      if (qrisBox && codBox) {
        qrisBox.style.display = method === "QRIS" ? "block" : "none";
        codBox.style.display = method === "COD" ? "block" : "none";
      }
    });
  });

  const countdownEl = document.getElementById("qrisCountdown");
  if (countdownEl) {
    let remaining = 600; // 10 menit
    setInterval(() => {
      if (remaining <= 0) return;
      remaining -= 1;
      const mins = String(Math.floor(remaining / 60)).padStart(2, "0");
      const secs = String(remaining % 60).padStart(2, "0");
      countdownEl.textContent = `${mins}:${secs}`;
    }, 1000);
  }

  // 3. Pemilih Rating Bintang 1–5 (Penilaian)
  const starPicker = document.getElementById("starPicker");
  const ratingInput = document.getElementById("ratingValueInput");
  if (starPicker && ratingInput) {
    const starBtns = starPicker.querySelectorAll("[data-star]");
    const paintStars = (val) => {
      starBtns.forEach((b) => {
        b.classList.toggle("active", Number(b.dataset.star) <= val);
      });
    };

    starBtns.forEach((btn) => {
      btn.addEventListener("click", () => {
        const val = Number(btn.dataset.star);
        ratingInput.value = val;
        paintStars(val);
      });
    });
  }
});
