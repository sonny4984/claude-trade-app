const opened = new WeakMap(); // 매번 다시 풀지 않는다
function bytes(entry) {
  if (!opened.has(entry)) {
    const s = atob(entry[1]);
    const b = new Uint8Array(s.length);
    for (let i = 0; i < s.length; i++) b[i] = s.charCodeAt(i);
    opened.set(entry, b);
  }
  return opened.get(entry);
}

/** files: { "/경로": [종류, base64] } */
export function serve(files, req) {
  if (req.method !== "GET" && req.method !== "HEAD") return new Response(null, { status: 405, headers: { Allow: "GET, HEAD" } });
  const url = new URL(req.url);
  const path = url.pathname;
  if (!path.endsWith("/") && Object.hasOwn(files, `${path}/index.html`)) return Response.redirect(`${url.origin}${path}/${url.search}`, 307);
  const name = path.endsWith("/") ? `${path}index.html` : path;
  if (!Object.hasOwn(files, name)) return new Response("없는 주소입니다.", { status: 404, headers: { "Content-Type": "text/plain; charset=utf-8" } });
  const [type] = files[name];
  const headers = {
    "Content-Type": type,
    "X-Content-Type-Options": "nosniff",
    "X-Frame-Options": "DENY",
    "Referrer-Policy": "no-referrer",
    "Strict-Transport-Security": "max-age=31536000",
    // assets 폴더의 이름은 내용이 바뀌면 함께 바뀐다. 나머지는 늘 새것인지 확인한다
    "Cache-Control": name.startsWith("/assets/") ? "public, max-age=31536000, immutable" : "no-cache",
  };
  return new Response(req.method === "HEAD" ? null : bytes(files[name]), { headers });
}
