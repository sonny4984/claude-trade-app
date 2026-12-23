import { handle, BASE } from "./api.js";

export default {
  fetch(req, env) {
    const url = new URL(req.url);
    if (url.pathname.startsWith(BASE)) return handle(req, env);
    if (url.pathname === "/") return Response.redirect(`${url.origin}/tacho/`, 302);
    return env.ASSETS.fetch(req);
  },
};
