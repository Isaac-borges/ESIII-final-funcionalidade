/**
 * Renderizacao -- PRONTA. Uma unica funcao render() le o estado
 * inteiro e redesenha a lista. Nada de manipulacao pontual de DOM
 * espalhada pelo projeto.
 */
import { state } from "./state.js";

export function render() {
  renderFormError();
  renderPhotoPreview();
  renderPatientList();
}

function renderFormError() {
  const container = document.getElementById("form-error-container");
  container.innerHTML = "";
  if (!state.formError) return;

  const box = document.createElement("div");
  box.className = "form-error";
  box.textContent = state.formError;
  container.appendChild(box);
}

function renderPatientList() {
  const list = document.getElementById("patient-list");
  const active = document.activeElement;
  const focusedCard = active?.matches(".patient-card") ? active.dataset.patientId : null;
  // Keep the existing form (and its draft) during updates for the same selection.
  const existingDetail = document.getElementById("patient-detail");
  const detail = existingDetail?.dataset.selectionVersion === String(state.selectionVersion)
    ? existingDetail : null;
  const fragment = document.createDocumentFragment();

  for (const patient of state.patients) {
    const selected = state.selectedPatientId === patient.id;
    const li = document.createElement("li");
    li.className = "patient-card" + (selected ? " patient-card--selected" : "");
    li.dataset.patientId = patient.id;
    li.tabIndex = 0;
    li.setAttribute("role", "button");
    li.setAttribute("aria-expanded", String(selected));
    if (selected) li.setAttribute("aria-controls", "patient-detail");

    const photo = document.createElement(patient.photoUrl ? "img" : "div");
    photo.className = "patient-card__photo";
    if (patient.photoUrl) {
      photo.src = patient.photoUrl;
      photo.alt = "";
    }
    const info = document.createElement("div");
    const name = document.createElement("p");
    name.className = "patient-card__name";
    name.textContent = patient.name;
    const meta = document.createElement("p");
    meta.className = "patient-card__meta";
    meta.textContent = `CNS ${patient.nationalId} · ${patient.active ? "ativo" : "inativo"}`;
    info.append(name, meta);
    const toggle = document.createElement("span");
    toggle.className = "patient-card__toggle";
    toggle.setAttribute("aria-hidden", "true");
    toggle.textContent = selected ? "▴" : "▾";
    li.append(photo, info, toggle);
    fragment.appendChild(li);

    if (selected) {
      const panel = detail || document.getElementById("patient-detail-template").content.firstElementChild.cloneNode(true);
      panel.dataset.selectionVersion = state.selectionVersion;
      panel.querySelector("#detail-title").textContent = "Atendimentos — " + patient.name;
      renderEncounters(panel);
      fragment.appendChild(panel);
    }
  }
  list.replaceChildren(fragment);
  if (focusedCard) {
    Array.from(list.querySelectorAll(".patient-card")).find(card => card.dataset.patientId === focusedCard)?.focus();
  } else if (detail?.contains(active)) {
    active.focus();
  }
}

function renderEncounters(panel) {
  const list = panel.querySelector("#encounter-list");
  const feedback = panel.querySelector("#encounter-feedback");
  const disabled = state.isLoadingEncounters || state.isSavingEncounter || Boolean(state.encounterError);
  panel.querySelector("#close-detail-button").disabled = state.isSavingEncounter;
  for (const control of panel.querySelector("#encounter-form").elements) {
    control.disabled = disabled;
  }
  feedback.textContent = state.encounterFeedback || "";
  feedback.className = "mt-2 mb-0 " + (state.encounterFeedback?.startsWith("Atendimento cadastrado") ? "text-success" : "text-danger");
  list.replaceChildren();
  if (state.isLoadingEncounters || state.encounterError || state.encounters.length === 0) {
    const message = document.createElement("li");
    message.className = state.encounterError ? "text-danger" : "text-muted";
    message.textContent = state.isLoadingEncounters ? "Carregando atendimentos..." :
      state.encounterError || "Nenhum atendimento registrado para este paciente.";
    list.appendChild(message);
    return;
  }
  for (const encounter of state.encounters) {
    const li = document.createElement("li");
    li.className = "encounter-item";
    li.dataset.encounterId = encounter.id;
    const title = document.createElement("p");
    title.className = "fw-semibold mb-1";
    title.textContent = encounter.chiefComplaint;
    const date = document.createElement("p");
    date.className = "patient-card__meta";
    const [day, time] = encounter.startedAt.split("T");
    date.textContent = day.split("-").reverse().join("/") + " às " + time;
    li.append(title, date);
    if (encounter.notes) {
      const notes = document.createElement("p");
      notes.className = "mb-0 mt-2";
      notes.textContent = encounter.notes;
      li.appendChild(notes);
    }
    list.appendChild(li);
  }
}

/**
 * ============================================================
 * TODO 14 (Encontro 2) -- preview de foto antes do envio
 * ============================================================
 * Le state.previewUrl (criado via URL.createObjectURL no
 * listener do <input type="file">) e mostra a imagem local,
 * antes de qualquer requisicao ao servidor.
 * ============================================================
 */
function renderPhotoPreview() {
  const container = document.getElementById("photo-preview");
  container.innerHTML = "";
  if (!state.previewUrl) return;

  const image = document.createElement("img");
  image.className = "photo-preview__image";
  image.src = state.previewUrl;
  image.alt = "Pre-visualizacao da foto do paciente";
  container.appendChild(image);
}
