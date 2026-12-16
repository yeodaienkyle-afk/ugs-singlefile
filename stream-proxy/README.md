# video stream proxy

videos.html can play a playlist one after another only if the browser can read
the video bytes. Google Drive blocks that for other sites, so by default the
player falls back to the Drive preview box, which never says "this video ended"
— autoplay and loop then wait for a tap.

Deploy this worker once and every video plays in the normal player instead:
real duration, real end event, autoplay / loop / shuffle all automatic.

1. dash.cloudflare.com → Workers & Pages → Create → Worker
2. paste `worker.js`, Deploy
3. copy the `https://<name>.<subdomain>.workers.dev` address
4. in videos.html, near the top of the playlist script, set:

```js
window.UGS_MEDIA_PROXY = "https://<name>.<subdomain>.workers.dev";
```

Free plan is enough: 100k requests a day, no bandwidth charge. Range requests
are forwarded, so seeking works and the browser only pulls what it plays.
