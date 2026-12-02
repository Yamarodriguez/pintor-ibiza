// Impide que Google indexe las direcciones temporales de Netlify
// (pintor-ibiza.netlify.app y las vistas previas *--pintor-ibiza.netlify.app),
// que duplicarían toda la web. Solo actúa en *.netlify.app: cuando el dominio
// pintor-ibiza.com apunte a Netlify, ese dominio no recibe la cabecera y no
// hay que acordarse de quitar nada.
export default async (request, context) => {
  const respuesta = await context.next();
  if (new URL(request.url).hostname.endsWith('.netlify.app')) {
    respuesta.headers.set('X-Robots-Tag', 'noindex, nofollow');
  }
  return respuesta;
};

export const config = { path: '/*' };
