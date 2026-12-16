/* UGS video stream proxy — Cloudflare Worker
 *
 * Google Drive will not give file bytes to another site's <video> element
 * (cross-site requests get a 403), so videos.html falls back to the Drive
 * preview box, which cannot report when a video ends. This worker fetches the
 * file server-side and hands it back with CORS + range support, so the page
 * can play it in a normal <video> and autoplay / loop / shuffle work.
 *
 * Setup: dash.cloudflare.com -> Workers & Pages -> Create -> Worker,
 * paste this file, Deploy, then put the workers.dev URL into videos.html:
 *     window.UGS_MEDIA_PROXY = "https://<name>.<subdomain>.workers.dev";
 * Free plan is enough (100k requests/day, no bandwidth charge).
 */
export default {
  async fetch(request) {
    const url = new URL(request.url);
    const id = url.searchParams.get("id") || "";
    if (!/^[A-Za-z0-9_-]{10,80}$/.test(id)) {
      return new Response("bad id", { status: 400, headers: { "Access-Control-Allow-Origin": "*" } });
    }
    const target = "https://drive.usercontent.google.com/download?id=" +
      encodeURIComponent(id) + "&export=download&confirm=t";

    const upstream = {};
    const range = request.headers.get("Range");
    if (range) upstream["Range"] = range;

    const r = await fetch(target, { headers: upstream, redirect: "follow" });

    const h = new Headers();
    h.set("Content-Type", r.headers.get("Content-Type") || "video/mp4");
    h.set("Accept-Ranges", "bytes");
    h.set("Content-Disposition", "inline");
    h.set("Access-Control-Allow-Origin", "*");
    h.set("Access-Control-Expose-Headers", "Content-Length, Content-Range, Accept-Ranges");
    const cr = r.headers.get("Content-Range");
    if (cr) h.set("Content-Range", cr);
    const cl = r.headers.get("Content-Length");
    if (cl) h.set("Content-Length", cl);
    if (r.status === 206) h.set("Cache-Control", "public, max-age=86400");

    if (request.method === "OPTIONS") {
      return new Response(null, { status: 204, headers: h });
    }
    return new Response(r.body, { status: r.status, headers: h });
  }
};
