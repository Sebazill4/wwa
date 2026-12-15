/**
 * Baby shower de Eduardo: confirmaciones y lista de regalos.
 *
 * doPost sin "tipo": confirmación de asistencia → pestaña "Invitados"
 *   (Fecha de respuesta, Nombre, Apellido, ¿Asiste?, Personas, Notas).
 *   Si la misma persona confirma de nuevo (mismo nombre y apellido), se actualiza su fila.
 * doPost con tipo "regalo": reserva de un regalo → pestaña "Reservas"
 *   (Fecha, Nombre, Apellido, ID regalo, Regalo, Cantidad). La pestaña "Regalos" suma las reservas.
 * doGet: entrega la lista de regalos con lo que falta, para la página de regalos.
 */
const HOJA = 'Invitados';
const HOJA_REGALOS = 'Regalos';
const HOJA_RESERVAS = 'Reservas';

const limpiar = s => String(s || '').trim().replace(/\s+/g, ' ').slice(0, 60);

function listaRegalos() {
  const hoja = SpreadsheetApp.getActiveSpreadsheet().getSheetByName(HOJA_REGALOS);
  const filas = hoja.getRange(2, 1, Math.max(hoja.getLastRow() - 1, 1), 11).getDisplayValues();
  return filas.filter(f => f[0]).map(f => ({
    id: f[0], categoria: f[1], regalo: f[2], detalle: f[3], cuando: f[4],
    necesita: Number(f[5]) || 0, reservados: Number(f[6]) || 0, faltan: Number(f[7]) || 0,
    precio: f[8], donde: f[9], buscar: f[10] || f[2]
  }));
}

function resumenReservas() {
  const hoja = SpreadsheetApp.getActiveSpreadsheet().getSheetByName(HOJA_RESERVAS);
  const n = hoja.getLastRow() - 1;
  if (n < 1) return { reservas: 0, personas: 0 };
  const datos = hoja.getRange(2, 2, n, 2).getValues();
  const personas = new Set(datos.map(f => (String(f[0]).trim() + ' ' + String(f[1]).trim()).toLowerCase()));
  return { reservas: n, personas: personas.size };
}

function doGet(e) {
  const json = JSON.stringify(Object.assign({ regalos: listaRegalos() }, resumenReservas()));
  const cb = e && e.parameter && e.parameter.callback;
  if (cb && /^[A-Za-z_$][\w$]*$/.test(cb)) {
    return ContentService.createTextOutput(cb + '(' + json + ')').setMimeType(ContentService.MimeType.JAVASCRIPT);
  }
  return ContentService.createTextOutput(json).setMimeType(ContentService.MimeType.JSON);
}

function doPost(e) {
  const lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    const d = JSON.parse((e && e.postData && e.postData.contents) || '{}');
    const nombre = limpiar(d.nombre), apellido = limpiar(d.apellido);
    if (!nombre || !apellido) return ContentService.createTextOutput('falta nombre');
    if (d.tipo === 'regalo') return reservarRegalo(d, nombre, apellido);

    const asiste = d.asiste === 'si' ? 'Sí' : 'No';
    const personas = asiste === 'Sí' ? Math.max(1, Math.min(12, Number(d.personas) || 1)) : 0;
    const fila = [new Date(), nombre, apellido, asiste, personas];
    const hoja = SpreadsheetApp.getActiveSpreadsheet().getSheetByName(HOJA);
    const ultima = hoja.getLastRow(), clave = (nombre + ' ' + apellido).toLowerCase();
    let destino = 0;
    if (ultima >= 2) {
      const datos = hoja.getRange(2, 2, ultima - 1, 2).getValues();
      for (let i = 0; i < datos.length; i++) {
        if ((String(datos[i][0]).trim() + ' ' + String(datos[i][1]).trim()).toLowerCase() === clave) { destino = i + 2; break; }
      }
    }
    if (!destino) destino = ultima + 1;
    hoja.getRange(destino, 1, 1, fila.length).setValues([fila]);
    const nota = String(d.nota || '').trim().slice(0, 300);
    if (nota) hoja.getRange(destino, 6).setValue(nota);
    return ContentService.createTextOutput('ok');
  } finally {
    lock.releaseLock();
  }
}

function reservarRegalo(d, nombre, apellido) {
  const item = listaRegalos().find(r => r.id === String(d.id || ''));
  if (!item) return ContentService.createTextOutput('regalo no existe');
  const cantidad = Math.max(1, Math.min(item.faltan, Math.floor(Number(d.cantidad) || 1)));
  if (item.faltan <= 0) return ContentService.createTextOutput('completo');
  SpreadsheetApp.getActiveSpreadsheet().getSheetByName(HOJA_RESERVAS)
    .appendRow([new Date(), nombre, apellido, item.id, item.regalo, cantidad]);
  return ContentService.createTextOutput('ok');
}
