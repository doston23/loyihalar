// Sherik bilan birga o'ynash: aloqa qismi. Claude ichida "room" imkoniyati, oddiy saytda brauzerdan brauzerga (WebRTC, PeerJS)
const toza = v => { if (!Array.isArray(v) || v.length != 21) return null; const o = v.slice(0, 21); for (let i = 0; i < 19; i++) if (typeof o[i] != 'number' || !isFinite(o[i]) || Math.abs(o[i]) > 1e5) return null; o[19] = String(o[19]).slice(0, 14); o[20] = String(o[20]).slice(0, 64); return o; };
const kutub = u => new Promise((ok, no) => { if (window.Peer) return ok(); const s = document.createElement('script'); s.src = u; s.onload = ok; s.onerror = no; document.head.append(s); });
const TARMOQ = () => window.PEER_OPT || {};
/** xona: {yubor(holat), berkit(), tur}; cb.keldi(id, holat), cb.ketdi(id), cb.uzildi(sabab) */
export async function ulan(kod, ega, cb) {
  const nm = 'toshko-' + kod;
  if (window.claude?.use) {
    const r = await Promise.race([window.claude.use('room'), new Promise(k => setTimeout(() => k(null), 15000))]).catch(() => null); if (!r) throw Error('yopiq'); let g; try { g = await r.join(nm); } catch (e) { throw Error(e?.code == 'not_granted' || e?.code == 'not_permitted' ? 'yopiq' : 'tarmoq'); }
    const bor = new Set(); g.onPeers(c => { for (const p of c.peers) { if (p.sameTab || p.kind == 'agent') continue; const s = toza(p.presence.h); if (s) { bor.add(p.peer); cb.keldi(p.peer, s, p.presence.n); } } for (const p of c.left) if (bor.delete(p.peer)) cb.ketdi(p.peer); }, () => cb.uzildi('aloqa'));
    let n = 0; return { tur: 'room', id: () => (g.peers().find(p => p.sameTab) || {}).peer, yubor: h => { g.presence({ h, n: n++ }).catch(() => { }); }, berkit: () => { g.leave().catch(() => { }); } };
  }
  try { await kutub('peerjs.min.js'); } catch { throw Error('tarmoq'); }
  return new Promise((ok, no) => {
    const P = new window.Peer(ega ? nm : undefined, TARMOQ()), C = new Map(), H = new Map(); let tir = false, yop = false, n = 0; const tg = setTimeout(() => { if (!tir) { P.destroy(); no(Error('topilmadi')); } }, 14000);
    const x = { tur: 'p2p', id: () => ega ? 'ega' : P.id, yubor: h => { const m = ega ? { h: [['ega', h, n], ...[...H].map(([i, q]) => [i, q[0], q[1]])], n } : { h, n }; n++; for (const [, c] of C) if (c.open && (c.dataChannel?.bufferedAmount || 0) < 20000) try { c.send(m); } catch { } }, berkit: () => { yop = true; P.destroy(); } }, tayyor = () => { if (tir) return; tir = true; clearTimeout(tg); ok(x); };
    const ket = id => { if (C.delete(id)) { H.delete(id); if (ega) cb.ketdi(id); else if (!yop) { cb.uzildi('ega'); P.destroy(); } } };
    const ulash = c => { c.on('open', () => { if (ega && C.size >= 7) { c.close(); return; } C.set(c.peer, c); if (!ega) tayyor(); }); c.on('data', m => { if (!m || typeof m != 'object' || !C.has(c.peer)) return; if (ega) { const s = toza(m.h), k = +m.n || 0, o = H.get(c.peer); if (s && !(o && k < o[1] && o[1] - k < 200)) { H.set(c.peer, [s, k]); cb.keldi(c.peer, s, k); } } else if (Array.isArray(m.h)) { const bor = new Set(); for (const e of m.h.slice(0, 9)) { if (!Array.isArray(e)) continue; const id = String(e[0]).slice(0, 64); if (id == P.id) continue; const s = toza(e[1]); if (s) { bor.add(id); H.set(id, [s, +e[2] || 0]); cb.keldi(id, s, +e[2] || 0); } } for (const id of [...H.keys()]) if (!bor.has(id)) { H.delete(id); cb.ketdi(id); } } }); c.on('close', () => ket(c.peer)); c.on('iceStateChanged', s => { if (s == 'failed' || s == 'closed') ket(c.peer); }); };
    P.on('open', () => { if (ega) tayyor(); else ulash(P.connect(nm, { reliable: false, serialization: 'json' })); }); P.on('connection', c => ega ? ulash(c) : c.close()); P.on('disconnected', () => { if (!yop) try { P.reconnect(); } catch { } });
    P.on('error', e => { const t = e.type; if (!tir) { clearTimeout(tg); P.destroy(); no(Error(t == 'unavailable-id' ? 'band' : t == 'peer-unavailable' ? 'topilmadi' : 'tarmoq')); } });
  });
}
