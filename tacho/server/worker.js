import { handle, BASE } from "./api.js";

export default {
  fetch(req, env) {
    const url = new URL(req.url);
    // 입장 코드가 암호화되지 않은 채 오가지 않게 한다
    if (url.protocol === "http:" && url.hostname.endsWith(".workers.dev")) return Response.redirect(`https://${url.host}${url.pathname}${url.search}`, 301);
    if (url.pathname.startsWith(BASE)) return handle(req, env);
    if (url.pathname === "/") return Response.redirect(`${url.origin}/tacho/`, 302);
    return env.ASSETS.fetch(req);
  },
};
