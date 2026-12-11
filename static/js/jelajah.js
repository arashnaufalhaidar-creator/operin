/**
 * jelajah.js — Interaksi halaman Jelajah Barang:
 * - Toggle panel filter multi-kriteria
 * - Autocomplete saran pencarian dari /api/products/suggest
 * - Auto-submit saat pilihan urutkan berubah
 * - Simulasi aksi pada Empty State (PRD 3.2.g)
 */

document.addEventListener("DOMContentLoaded", () => {
  const form = document.getElementById("jelajahForm");
  const filterBtn = document.getElementById("toggleFilterBtn");
  const filterPanel = document.getElementById("filterPanel");
  const sortSelect = document.getElementById("sortSelect");
  const searchInput = document.getElementById("searchInput");
  const autoBox = document.getElementById("autocompleteBox");

  if (filterBtn && filterPanel) {
    filterBtn.addEventListener("click", () => {
      const isOpen = filterPanel.classList.toggle("open");
      filterBtn.classList.toggle("active", isOpen);
      filterBtn.setAttribute("aria-expanded", String(isOpen));
    });
  }

  if (sortSelect && form) {
    sortSelect.addEventListener("change", () => form.submit());
  }

  // Autocomplete & Rekomendasi Pencarian
  let debounceTimer = null;
  if (searchInput && autoBox) {
    const loadSuggestions = async (query) => {
      try {
        const res = await fetch(`/api/products/suggest?q=${encodeURIComponent(query)}`);
        const items = await res.json();
        if (!items.length) {
          autoBox.classList.remove("open");
          return;
        }
        autoBox.innerHTML = items
          .map(
            (item) => `
            <a href="/produk/${item.id}" class="autocomplete-item">
              <div>
                <strong>${item.title}</strong>
                <div style="font-size:11px;color:var(--text-secondary);">${item.category}</div>
              </div>
              <span style="font-weight:700;color:var(--magenta);">${Operin.formatRupiah(item.price)}</span>
            </a>
          `
          )
          .join("");
        autoBox.classList.add("open");
      } catch (err) {
        autoBox.classList.remove("open");
      }
    };

    searchInput.addEventListener("input", () => {
      clearTimeout(debounceTimer);
      debounceTimer = setTimeout(() => loadSuggestions(searchInput.value.trim()), 180);
    });

    searchInput.addEventListener("focus", () => {
      if (searchInput.value.trim().length >= 0) {
        loadSuggestions(searchInput.value.trim());
      }
    });

    document.addEventListener("click", (e) => {
      if (!autoBox.contains(e.target) && e.target !== searchInput) {
        autoBox.classList.remove("open");
      }
    });
  }

  // Simulasi Empty State (PRD 3.2.g)
  const simNotifyBtn = document.getElementById("simNotifyBtn");
  if (simNotifyBtn) {
    simNotifyBtn.addEventListener("click", () => {
      Operin.showToast(
        "Simulasi: Notifikasi pencarian diaktifkan. Kamu akan diberi tahu jika barang tersedia.",
        "success"
      );
    });
  }

  const simRequestBtn = document.getElementById("simRequestBtn");
  if (simRequestBtn) {
    simRequestBtn.addEventListener("click", () => {
      Operin.showToast(
        "Simulasi: Permintaan barang berhasil dicatat untuk komunitas mahasiswa UI.",
        "info"
      );
    });
  }
});
