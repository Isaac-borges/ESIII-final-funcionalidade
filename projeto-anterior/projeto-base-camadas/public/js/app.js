/**
 * Orquestracao -- PRONTA. Liga os elementos do DOM as acoes de
 * estado + api. Nenhuma logica de negocio mora aqui.
 */
import { listPatients, createPatient, uploadPatientPhoto, listEncounters, createEncounter } from "./api.js";
import { state, setPatients, addPatient, clearFormError, setPreviewUrl, selectPatient, setEncounters, setEncounterError, setSavingEncounter, addEncounter } from "./state.js";
import { render } from "./render.js";
import { renderApiError } from "./errors.js";

async function init() {
  try {
    const patients = await listPatients();
    setPatients(patients);
  } catch (err) {
    renderApiError(err.apiError);
  }
  render();
}

const form = document.getElementById("patient-form");
const photoInput = form.elements.photo;

// Preview local: nenhuma requisicao ao servidor acontece aqui.
photoInput.addEventListener("change", () => {
  const file = photoInput.files[0];
  setPreviewUrl(file ? URL.createObjectURL(file) : null);
  render();
});

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  clearFormError();

  const file = photoInput.files[0];
  const payload = {
    name: form.name.value,
    birthDate: form.birthDate.value,
    nationalId: form.nationalId.value,
  };

  try {
    const created = await createPatient(payload);
    const patient = file ? await uploadPatientPhoto(created.id, file) : created;
    addPatient(patient);
    form.reset();
    setPreviewUrl(null);
  } catch (err) {
    renderApiError(err.apiError);
  }
  render();
});

const patientList = document.getElementById("patient-list");

function errorMessage(err) {
  return err.apiError?.error?.message || "Falha inesperada. Tente novamente.";
}

async function openPatientDetail(id) {
  if (state.isSavingEncounter) return;
  if (state.selectedPatientId === id) {
    selectPatient(null);
    render();
    return;
  }
  const version = selectPatient(id);
  render();
  try {
    const encounters = await listEncounters(id);
    if (state.selectionVersion !== version) return;
    setEncounters(encounters);
  } catch (err) {
    if (state.selectionVersion !== version) return;
    setEncounterError(errorMessage(err));
  }
  render();
}

patientList.addEventListener("click", (event) => {
  if (event.target.closest("#close-detail-button")) {
    if (state.isSavingEncounter) return;
    const id = state.selectedPatientId;
    selectPatient(null);
    render();
    patientList.querySelector(`[data-patient-id="${id}"]`)?.focus();
    return;
  }
  const card = event.target.closest("[data-patient-id]");
  if (card) openPatientDetail(Number(card.dataset.patientId));
});

patientList.addEventListener("keydown", (event) => {
  if (!event.target.matches(".patient-card")) return;
  if (event.key === "Enter" || event.key === " ") {
    event.preventDefault();
    openPatientDetail(Number(event.target.dataset.patientId));
  }
});

patientList.addEventListener("submit", async (event) => {
  if (event.target.id !== "encounter-form") return;
  event.preventDefault();
  if (state.isSavingEncounter || state.isLoadingEncounters || state.encounterError || state.selectedPatientId === null) return;
  const form = event.target;
  const patientId = state.selectedPatientId;
  const version = state.selectionVersion;
  const payload = {
    startedAt: form.elements.startedAt.value,
    chiefComplaint: form.elements.chiefComplaint.value.trim(),
    notes: form.elements.notes.value.trim(),
  };
  if (!payload.chiefComplaint) {
    state.encounterFeedback = "Informe a queixa principal.";
    render();
    return;
  }
  state.encounterFeedback = null;
  setSavingEncounter(true);
  render();
  try {
    const encounter = await createEncounter(patientId, payload);
    if (state.selectionVersion !== version) return;
    addEncounter(encounter);
    form.reset();
    state.encounterFeedback = "Atendimento cadastrado com sucesso.";
  } catch (err) {
    if (state.selectionVersion === version) state.encounterFeedback = errorMessage(err);
  } finally {
    if (state.selectionVersion === version) {
      setSavingEncounter(false);
      render();
    }
  }
});

init();
