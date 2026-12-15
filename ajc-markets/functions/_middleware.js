// Password gate for the whole site. Set SITE_PASSWORD in Cloudflare Pages > Settings > Variables (encrypted).
export async function onRequest({ request, env, next }) {
  const expected = env.SITE_PASSWORD;
  if (!expected) return new Response("Site locked: password not configured.", { status: 503 });
  const auth = request.headers.get("Authorization") || "";
  if (auth.startsWith("Basic ")) {
    try {
      const pass = atob(auth.slice(6)).split(":").slice(1).join(":");
      if (pass.length === expected.length && pass === expected) {
        const res = await next();
        const out = new Response(res.body, res);
        out.headers.set("Cache-Control", "private, no-store");
        out.headers.set("X-Robots-Tag", "noindex");
        return out;
      }
    } catch (e) {}
  }
  return new Response("Password required.", {
    status: 401,
    headers: { "WWW-Authenticate": 'Basic realm="AJC Market Monitor", charset="UTF-8"' },
  });
}
