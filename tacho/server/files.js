/** files: { "/경로": [종류, base64] } */
export function serve(files, req) {
  if (req.method !== "GET" && req.method !== "HEAD") return new Response(null, { status: 405, headers: { Allow: "GET, HEAD" } });
  const url = new URL(req.url);
  const path = url.pathname;
  if (!path.endsWith("/") && Object.hasOwn(files, `${path}/index.html`)) return Response.redirect(`${url.origin}${path}/${url.search}`, 307);
  const name = path.endsWith("/") ? `${path}index.html` : path;
  if (!Object.hasOwn(files, name)) return new Response("없는 주소입니다.", { status: 404, headers: { "Content-Type": "text/plain; charset=utf-8" } });
  const [type, data] = files[name];
  const headers = {
    "Content-Type": type,
    "X-Content-Type-Options": "nosniff",
    // assets 폴더의 이름은 내용이 바뀌면 함께 바뀐다. 나머지는 늘 새것인지 확인한다
    "Cache-Control": name.startsWith("/assets/") ? "public, max-age=31536000, immutable" : "no-cache",
  };
  return new Response(req.method === "HEAD" ? null : Uint8Array.from(atob(data), (c) => c.charCodeAt(0)), { headers });
}
