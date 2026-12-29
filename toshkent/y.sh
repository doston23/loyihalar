cat a.js b.js post.js z.js > scene.js
curl -s -m 3 -o /dev/null http://127.0.0.1:8128/index.html || { (setsid nohup python3 -m http.server 8128 --bind 127.0.0.1 >/dev/null 2>&1 &); sleep 1; }
