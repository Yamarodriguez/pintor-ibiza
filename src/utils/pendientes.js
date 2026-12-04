/* Los textos llevan marcadores [PENDIENTE: …] donde falta un dato que solo
   puede dar el propietario. No deben llegar nunca a la web publicada:
   Google los leería como contenido sin terminar. Se quitan en la build y
   siguen en los JSON, donde los encuentra scripts/antes-de-publicar.py.

   Reglas:
   - Una pregunta frecuente cuya respuesta tiene un PENDIENTE se quita
     entera (en el HTML y en el JSON-LD): una pregunta a medio contestar
     no sirve.
   - En el resto del texto se quita solo el marcador. Si el párrafo se
     queda vacío, se quita el párrafo, y si una sección se queda solo con
     su título, se quita la sección. */

const MARCADOR = /\s*\[PENDIENTE:[^\]]*\]/g;

export const tienePendiente = (texto) => /PENDIENTE/.test(String(texto ?? ''));

/* Preguntas frecuentes de pagina.faq que se pueden publicar. */
export const faqPublicable = (faq) =>
  (faq ?? []).filter((f) => !tienePendiente(f.pregunta) && !tienePendiente(f.respuesta));

export function sinPendientes(html) {
  if (!tienePendiente(html)) return html;
  return html
    .replace(/<details class="pregunta">(?:(?!<\/details>)[\s\S])*?PENDIENTE[\s\S]*?<\/details>/g, '')
    .replace(MARCADOR, '')
    .replace(/<p>\s*<\/p>/g, '')
    .replace(/<section class="seccion[^"]*"><div class="contenedor"><div class="prosa"><h2>[^<]*<\/h2><\/div><\/div><\/section>\n?/g, '');
}
