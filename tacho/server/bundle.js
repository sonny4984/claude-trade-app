// 화면 파일까지 한 파일에 담는다. 파일을 따로 올릴 수 없는 곳에서 Cloudflare에 올릴 때 쓴다.
// node tacho/server/bundle.js <만들 파일>   (먼저 npm run build:shared)
import { readdirSync, readFileSync, writeFileSync } from "node:fs";
import { extname, join, resolve } from "node:path";

const dir = resolve("dist-shared");
const TYPE = { ".html": "text/html; charset=utf-8", ".js": "text/javascript; charset=utf-8", ".css": "text/css; charset=utf-8", ".png": "image/png", ".svg": "image/svg+xml", ".json": "application/json", ".webmanifest": "application/manifest+json", ".ico": "image/x-icon", ".woff2": "font/woff2" };
const files = {};
for (const f of readdirSync(dir, { recursive: true, withFileTypes: true })) {
  if (!f.isFile()) continue;
  const path = join(f.parentPath, f.name);
  const type = TYPE[extname(f.name)];
  if (!type) throw new Error(`모르는 파일 종류: ${path}`);
  files[path.slice(dir.length).replaceAll("\\", "/")] = [type, readFileSync(path).toString("base64")];
}
if (!files["/tacho/index.html"]) throw new Error("먼저 npm run build:shared 를 하세요.");

writeFileSync(process.argv[2], `import worker from ${JSON.stringify(resolve("tacho/server/worker.js"))};
import { serve } from ${JSON.stringify(resolve("tacho/server/files.js"))};
const files = ${JSON.stringify(files)};
export default { fetch: (req, env, ctx) => worker.fetch(req, { ...env, ASSETS: { fetch: (r) => serve(files, r) } }, ctx) };
`);
