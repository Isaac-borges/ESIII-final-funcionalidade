/**
 * Estado central da aplicacao -- PRONTO.
 * Nada no projeto manipula o DOM direto: tudo passa por aqui,
 * e render.js le esse estado para desenhar a tela de novo.
 */
export const state = {
  patients: [],
  selectedPatientId: null,
  selectionVersion: 0,
  encounters: [],
  isLoadingEncounters: false,
  isSavingEncounter: false,
  encounterError: null,
  encounterFeedback: null,
  formError: null,
  fieldErrors: {},
  previewUrl: null,
};

export function setPatients(patients) {
  state.patients = patients;
}

export function addPatient(patient) {
  state.patients = [...state.patients, patient].sort((a, b) => a.name.localeCompare(b.name));
}

export function setFormError(message, fieldErrors = {}) {
  state.formError = message;
  state.fieldErrors = fieldErrors;
}

export function clearFormError() {
  state.formError = null;
  state.fieldErrors = {};
}

export function setPreviewUrl(url) {
  if (state.previewUrl) URL.revokeObjectURL(state.previewUrl);
  state.previewUrl = url;
}

export function selectPatient(id) {
  state.selectedPatientId = id;
  state.selectionVersion += 1;
  state.encounters = [];
  state.isLoadingEncounters = id !== null;
  state.isSavingEncounter = false;
  state.encounterError = null;
  state.encounterFeedback = null;
  return state.selectionVersion;
}

export function setEncounters(encounters) {
  state.encounters = encounters;
  state.isLoadingEncounters = false;
  state.encounterError = null;
}

export function setEncounterError(message) {
  state.encounterError = message;
  state.isLoadingEncounters = false;
}

export function setSavingEncounter(value) {
  state.isSavingEncounter = value;
}

export function addEncounter(encounter) {
  state.encounters = [encounter, ...state.encounters]
    .sort((a, b) => b.startedAt.localeCompare(a.startedAt) || b.id - a.id);
}
