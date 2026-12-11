/**
 * jual.js — Wizard 3 Tahap Jual Barang (PRD 3.4):
 * Tahap 1: Informasi Barang + Preview Foto (maks 5)
 * Tahap 2: Detail & Harga
 * Tahap 3: Preview Kartu Produk sebelum Publikasi
 */

document.addEventListener("DOMContentLoaded", () => {
  let currentStep = 1;
  let uploadedPreviewDataUrl = "";

  const btnPrev = document.getElementById("btnSellPrev");
  const btnNext = document.getElementById("btnSellNext");
  const btnSubmit = document.getElementById("btnSellSubmit");
  const photoInput = document.getElementById("photoInput");
  const previewList = document.getElementById("uploadPreviewList");

  const titleEl = document.getElementById("sellTitle");
  const catEl = document.getElementById("sellCategory");
  const priceEl = document.getElementById("sellPrice");
  const usageEl = document.getElementById("sellUsage");
  const locEl = document.getElementById("sellLocation");
  const descEl = document.getElementById("sellDescription");

  // Pill radio Kondisi
  document.querySelectorAll("#conditionPills .condition-pill-label").forEach((label) => {
    label.addEventListener("click", () => {
      document.querySelectorAll("#conditionPills .condition-pill-label").forEach((l) => l.classList.remove("selected"));
      label.classList.add("selected");
    });
  });

  // Preview unggah foto maks 5
  if (photoInput && previewList) {
    photoInput.addEventListener("change", () => {
      previewList.innerHTML = "";
      const files = Array.from(photoInput.files || []).slice(0, 5);
      if ((photoInput.files || []).length > 5) {
        Operin.showToast("Maksimal 5 foto yang akan diunggah.", "info");
      }
      files.forEach((file, idx) => {
        const reader = new FileReader();
        reader.onload = (ev) => {
          const img = document.createElement("img");
          img.src = ev.target.result;
          img.alt = file.name;
          img.className = "upload-preview-thumb";
          previewList.appendChild(img);
          if (idx === 0) uploadedPreviewDataUrl = ev.target.result;
        };
        reader.readAsDataURL(file);
      });
    });
  }

  const getSelectedCondition = () => {
    const checked = document.querySelector('input[name="condition"]:checked');
    return checked ? checked.value : "Seperti baru";
  };

  const updatePreviewPane = () => {
    document.getElementById("previewCardTitle").textContent = titleEl.value.trim() || "Nama Barang";
    document.getElementById("previewCardPrice").textContent = Operin.formatRupiah(priceEl.value || 0);
    document.getElementById("previewCardCondition").textContent = getSelectedCondition();
    document.getElementById("previewCardLocation").textContent = locEl.value || "Fasilkom";
    document.getElementById("previewCategory").textContent = catEl.value || "-";
    document.getElementById("previewUsage").textContent = usageEl.value || "-";
    document.getElementById("previewLocation").textContent = locEl.value || "-";
    document.getElementById("previewDescription").textContent = descEl.value.trim() || "-";

    if (uploadedPreviewDataUrl) {
      document.getElementById("previewCardImg").src = uploadedPreviewDataUrl;
    }
  };

  const renderStep = () => {
    document.querySelectorAll("[data-step-pane]").forEach((pane) => {
      pane.classList.toggle("active", Number(pane.dataset.stepPane) === currentStep);
    });

    document.querySelectorAll("[data-step-indicator]").forEach((ind) => {
      const stepNum = Number(ind.dataset.stepIndicator);
      ind.classList.toggle("active", stepNum === currentStep);
      ind.classList.toggle("done", stepNum < currentStep);
    });

    btnPrev.style.visibility = currentStep === 1 ? "hidden" : "visible";
    btnNext.style.display = currentStep === 3 ? "none" : "inline-flex";
    btnSubmit.style.display = currentStep === 3 ? "inline-flex" : "none";

    if (currentStep === 3) {
      updatePreviewPane();
    }
  };

  btnNext.addEventListener("click", () => {
    if (currentStep === 1) {
      if (!titleEl.value.trim() || !catEl.value) {
        Operin.showToast("Lengkapi judul barang dan kategori terlebih dahulu.", "error");
        return;
      }
    }
    if (currentStep === 2) {
      if (!priceEl.value || Number(priceEl.value) <= 0 || !descEl.value.trim()) {
        Operin.showToast("Lengkapi harga jual dan deskripsi barang terlebih dahulu.", "error");
        return;
      }
    }
    if (currentStep < 3) {
      currentStep += 1;
      renderStep();
    }
  });

  btnPrev.addEventListener("click", () => {
    if (currentStep > 1) {
      currentStep -= 1;
      renderStep();
    }
  });

  renderStep();
});
