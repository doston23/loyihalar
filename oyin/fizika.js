// Jolt Physics: mashina, odam, to'qnashuvlar
import initJolt from './vendor/jolt.js';
export async function fizika(D) {
  const J = await initJolt(), S = new J.JoltSettings(); const NM = 0, MV = 1;
  const f = new J.ObjectLayerPairFilterTable(4); for (const [a, b] of [[0, 1], [1, 1], [0, 2], [1, 2], [2, 2], [0, 3], [1, 3]]) f.EnableCollision(a, b); // 2 - tirbandlik, 3 - tiqilib qolgani (boshqa tirband mashinadan o'tib ketadi)
  const b0 = new J.BroadPhaseLayer(0), b1 = new J.BroadPhaseLayer(1), bp = new J.BroadPhaseLayerInterfaceTable(4, 2); bp.MapObjectToBroadPhaseLayer(NM, b0); for (const l of [1, 2, 3]) bp.MapObjectToBroadPhaseLayer(l, b1);
  S.mObjectLayerPairFilter = f; S.mBroadPhaseLayerInterface = bp; S.mObjectVsBroadPhaseLayerFilter = new J.ObjectVsBroadPhaseLayerFilterTable(bp, 2, f, 4); S.mMaxBodies = 6000; S.mMaxWorkerThreads = 0;
  const I = new J.JoltInterface(S), sys = I.GetPhysicsSystem(), bi = sys.GetBodyInterface(); const G = 11.5; sys.SetGravity(new J.Vec3(0, -G, 0));
  const v = new J.Vec3(0, 0, 0), rv = new J.RVec3(0, 0, 0), qt = new J.Quat(0, 0, 0, 1); const V3 = (x, y, z) => (v.Set(x, y, z), v), R3 = (x, y, z) => (rv.Set(x, y, z), rv), Q = (x, y, z, w) => (qt.Set(x, y, z, w), qt);
  const F = { J, bi, sys, G };
  const stat = (sh, x, y, z, fr = .9) => { const s = new J.BodyCreationSettings(sh, R3(x, y, z), Q(0, 0, 0, 1), J.EMotionType_Static, NM); s.mFriction = fr; const b = bi.CreateBody(s); bi.AddBody(b.GetID(), J.EActivation_DontActivate); J.destroy(s); return b; };
  stat(new J.BoxShape(new J.Vec3(26000, 1, 26000), .05), (D.X0 + D.X1) / 2, -1, (D.Z0 + D.Z1) / 2, 1);
  // binolar va daraxtlar — faqat yaqindagi bo'laklar
  const made = {}, TB = {}; const wall = (T, ax, az, bx, bz, h) => { const t = (a, b, c) => { const q = new J.Triangle(new J.Vec3(...a), new J.Vec3(...b), new J.Vec3(...c), 0); T.push_back(q); J.destroy(q); }; const A = [ax, -.5, az], B = [bx, -.5, bz], C = [bx, h, bz], E = [ax, h, az]; t(A, B, C); t(A, C, E); t(A, C, B); t(A, E, C); };
  F.chunk = (x, z) => {
    let n = 0; const C = 270; for (const a of [-140, 0, 140]) for (const b of [-140, 0, 140]) {
      const k = D.ck(x + a, z + b); if (made[k] || !D.built[k]) continue; made[k] = 1; const s = D.solid[k]; if (s && s.length) { const T = new J.TriangleList(); for (let i = 0; i < s.length; i += 5) wall(T, s[i], s[i + 1], s[i + 2], s[i + 3], Math.min(60, s[i + 4])); const ms = new J.MeshShapeSettings(T), r = ms.Create(); if (r.IsValid()) made[k] = stat(r.Get(), 0, 0, 0, .25); J.destroy(ms); J.destroy(T); }
      if (++n) return true; // bir kadrda bitta bo'lak
    } return false;
  };
  D.drop = k => { const b = made[k]; delete made[k]; if (b && b !== 1) F.drop(b); };
  const tsh = new J.CylinderShape(3, .24, .05), lsh = new J.CylinderShape(3, .16, .05), tb = new Map(); let tx = 1e9, tz = 1e9; tsh.AddRef(); lsh.AddRef();
  F.near = (x, z) => { if (Math.hypot(x - tx, z - tz) < 12) return; tx = x; tz = z; const want = new Set(), ks = new Set(); for (const a of [-45, 45]) for (const b of [-45, 45]) ks.add(D.ck(x + a, z + b)); for (const k of ks) for (const i of D.treeBy[k] || []) if (Math.hypot(D.trees[i * 4] - x, D.trees[i * 4 + 1] - z) < 45) want.add('t' + i); const LI = {}; for (const l of D.lamps) if (!l.f && Math.abs(l.x - x) < 45 && Math.abs(l.z - z) < 45) { want.add('l' + l.id); LI[l.id] = l; } for (const l of F.svet || []) if (Math.abs(l.x - x) < 45 && Math.abs(l.z - z) < 45) { want.add('s' + l.id); LI['s' + l.id] = l; } for (const [k, b] of tb) if (!want.has(k)) { F.drop(b); tb.delete(k); } for (const k of want) if (!tb.has(k)) { const i = k[0] == 's' ? k : +k.slice(1); tb.set(k, k[0] == 't' ? stat(tsh, D.trees[i * 4], 3, D.trees[i * 4 + 1], .4) : stat(lsh, LI[i].x, 3, LI[i].z, .4)); } };
  F.lampOff = l => { const b = tb.get('l' + l.id); if (b) { F.drop(b); tb.delete('l' + l.id); } };
  F.drop = b => { const id = b.GetID(); bi.RemoveBody(id); bi.DestroyBody(id); };
  // belgilar: teleminora oyoqlari, mehmonxona
  { const c = new J.CylinderShape(20, 9, .05); for (let i = 0; i < 3; i++) { const a = i / 3 * 6.2832 - .26; stat(c, 428 + Math.sin(a) * 44, 18, -3821 + Math.cos(a) * 44, .3); } stat(new J.CylinderShape(40, 9.5, .05), 428, 39, -3821, .3); for (const s of [-1, 1]) { const an = -s * [.42, .26][s > 0 ? 1 : 0] - Math.PI / 2, X = s * 19.25, w = new J.BodyCreationSettings(new J.BoxShape(new J.Vec3(20.7, 30, 9), .05), R3(249 + X * Math.cos(an) - 3 * Math.sin(an), 30, -4 - X * Math.sin(an) - 3 * Math.cos(an)), Q(0, Math.sin(an / 2), 0, Math.cos(an / 2)), J.EMotionType_Static, NM); bi.CreateAndAddBody(w, J.EActivation_DontActivate); J.destroy(w); } }

  // mashina qutisi (og'irlik markazi pastda)
  const shp = {}; F.shape = (k, m) => { if (shp[k]) return shp[k]; const b = new J.BoxShapeSettings(new J.Vec3(m.w / 2, (m.h - .3) / 2, m.l / 2), .08), o = new J.OffsetCenterOfMassShapeSettings(new J.Vec3(0, -(m.h - .3) / 2 + .12, 0), b); const s = o.Create().Get(); s.AddRef(); return shp[k] = s; };
  // tana markazi: y0 = .3+(h-.3)/2
  F.y0 = m => .3 + (m.h - .3) / 2;
  F.box = (k, m, x, z, ry, y = 0) => { const s = new J.BodyCreationSettings(F.shape(k, m), R3(x, y + F.y0(m) + .02, z), Q(0, Math.sin(ry / 2), 0, Math.cos(ry / 2)), J.EMotionType_Dynamic, MV); s.mOverrideMassProperties = J.EOverrideMassProperties_CalculateInertia; s.mMassPropertiesOverride.mMass = m.kg; s.mFriction = .35; s.mRestitution = .12; s.mAngularDamping = .4; s.mLinearDamping = .05; const b = bi.CreateBody(s); bi.AddBody(b.GetID(), J.EActivation_Activate); J.destroy(s); return b; };
  F.get = (b, o) => { const p = b.GetPosition(), q = b.GetRotation(); o.x = p.GetX(); o.y = p.GetY(); o.z = p.GetZ(); o.qx = q.GetX(); o.qy = q.GetY(); o.qz = q.GetZ(); o.qw = q.GetW(); const w = b.GetLinearVelocity(); o.vx = w.GetX(); o.vy = w.GetY(); o.vz = w.GetZ(); o.wy = b.GetAngularVelocity().GetY(); return o; };
  F.layer = (b, l) => bi.SetObjectLayer(b.GetID(), l); F.vel = (b, x, y, z) => bi.SetLinearVelocity(b.GetID(), V3(x, y, z)); F.ang = (b, x, y, z) => bi.SetAngularVelocity(b.GetID(), V3(x, y, z));
  F.put = (b, m, x, z, ry) => { bi.SetPositionAndRotation(b.GetID(), R3(x, F.y0(m) + .1, z), Q(0, Math.sin(ry / 2), 0, Math.cos(ry / 2)), J.EActivation_Activate); F.vel(b, 0, 0, 0); F.ang(b, 0, 0, 0); };

  // haqiqiy g'ildirakli mashina (o'yinchi uchun)
  F.vehicle = (b, m) => {
    const c = new J.VehicleConstraintSettings; c.mMaxPitchRollAngle = 1.05; c.mWheels.clear(); const y0 = F.y0(m);
    m.g.forEach(([x, y, z], i) => { const w = new J.WheelSettingsWV; const tr = .16; w.mPosition = V3(x, y + tr - y0 + .02, z); w.mSuspensionMinLength = .06; w.mSuspensionMaxLength = tr + .14; w.mSuspensionSpring.mFrequency = m.fr || 1.9; w.mSuspensionSpring.mDamping = .55; w.mRadius = m.r; w.mWidth = .2; w.mMaxSteerAngle = i < 2 ? .62 : 0; w.mMaxHandBrakeTorque = i < 2 ? 0 : 5000; w.mMaxBrakeTorque = m.br || 2600;
      const gl = m.grip || 1.25; w.mLongitudinalFriction.Clear(); for (const [a, q] of [[0, 0], [.06, 1.25], [.2, 1.05]]) w.mLongitudinalFriction.AddPoint(a, q * gl); w.mLateralFriction.Clear(); for (const [a, q] of [[0, 0], [4, 1.22], [22, i < 2 ? 1.05 : .92]]) w.mLateralFriction.AddPoint(a, q * gl); c.mWheels.push_back(w); });
    const k = new J.WheeledVehicleControllerSettings; k.mEngine.mMaxTorque = m.tq; k.mEngine.mMaxRPM = m.rpm || 6500; k.mEngine.mMinRPM = 900; k.mEngine.mInertia = .25; k.mTransmission.mClutchStrength = 10; k.mTransmission.mSwitchTime = .18; k.mTransmission.mShiftUpRPM = (m.rpm || 6500) * .86; k.mTransmission.mShiftDownRPM = 2400; const gr = k.mTransmission.mGearRatios; gr.clear(); for (const r of [3.1, 2.0, 1.42, 1.08, .86]) gr.push_back(r); const rr = k.mTransmission.mReverseGearRatios; rr.clear(); rr.push_back(-3.1);
    k.mDifferentials.clear(); for (const [a, e, t] of m.awd ? [[0, 1, .4], [2, 3, .6]] : [[0, 1, 1]]) { const d = new J.VehicleDifferentialSettings; d.mLeftWheel = a; d.mRightWheel = e; d.mDifferentialRatio = m.fd || 3.6; d.mEngineTorqueRatio = t; k.mDifferentials.push_back(d); J.destroy(d); } c.mController = k;
    c.mAntiRollBars.clear(); for (const [a, e] of [[0, 1], [2, 3]]) { const r = new J.VehicleAntiRollBar; r.mLeftWheel = a; r.mRightWheel = e; r.mStiffness = 9000; c.mAntiRollBars.push_back(r); J.destroy(r); }
    const vc = new J.VehicleConstraint(b, c); vc.SetVehicleCollisionTester(new J.VehicleCollisionTesterCastCylinder(MV, .05)); sys.AddConstraint(vc); const sl = new J.VehicleConstraintStepListener(vc); sys.AddStepListener(sl); const ct = J.castObject(vc.GetController(), J.WheeledVehicleController);
    const rgt = new J.Vec3(1, 0, 0), up = new J.Vec3(0, 1, 0);
    return { vc, inp: (f, r, br, hb) => { ct.SetDriverInput(f, r, br, hb); if (f || r || br || hb) bi.ActivateBody(b.GetID()); }, rpm: () => ct.GetEngine().GetCurrentRPM(), gear: () => ct.GetTransmission().GetCurrentGear(), wheel: (i, o) => { const w = J.castObject(vc.GetWheel(i), J.WheelWV); o.y = w.GetSettings().mPosition.GetY() - w.GetSuspensionLength(); o.a = w.GetRotationAngle(); o.s = w.GetSteerAngle(); o.om = w.GetAngularVelocity(); o.on = w.HasContact(); o.sl = w.HasContact() ? Math.abs(w.mLateralSlip || 0) : 0; return o; }, free: () => { sys.RemoveStepListener(sl); sys.RemoveConstraint(vc); } };
  };
  // piyoda qahramon
  {
    const cs = new J.CharacterVirtualSettings; const cap = new J.RotatedTranslatedShapeSettings(new J.Vec3(0, .9, 0), J.Quat.prototype.sIdentity(), new J.CapsuleShapeSettings(.58, .3)).Create().Get(); cap.AddRef(); cs.mShape = cap; cs.mMass = 80; cs.mMaxStrength = 120; cs.mMaxSlopeAngle = .9; cs.mSupportingVolume = new J.Plane(new J.Vec3(0, 1, 0), -.3); const ch = new J.CharacterVirtual(cs, R3(0, .1, 0), Q(0, 0, 0, 1), sys); const es = new J.ExtendedUpdateSettings, bf = new J.DefaultBroadPhaseLayerFilter(I.GetObjectVsBroadPhaseLayerFilter(), MV), of = new J.DefaultObjectLayerFilter(I.GetObjectLayerPairFilter(), MV), bd = new J.BodyFilter, sf = new J.ShapeFilter, gv = new J.Vec3(0, -G, 0);
    F.man = { set: (x, y, z) => { ch.SetPosition(R3(x, y, z)); ch.SetLinearVelocity(V3(0, 0, 0)); }, move: (dt, x, z, jump, o) => { const l = ch.GetLinearVelocity(); let vy = l.GetY(); const gr = ch.GetGroundState() == J.EGroundState_OnGround; if (gr && vy < .1) vy = jump ? 4.6 : 0; else vy -= G * dt; ch.SetLinearVelocity(V3(x, vy, z)); ch.ExtendedUpdate(dt, gv, es, bf, of, bd, sf, I.GetTempAllocator()); const p = ch.GetPosition(); o.x = p.GetX(); o.y = p.GetY(); o.z = p.GetZ(); o.gr = gr; return o; } };
    // kamera devorga kirib ketmasin
    const rs = new J.RayCastSettings, col = new J.CastRayClosestHitCollisionCollector, sfl = new J.SpecifiedObjectLayerFilter ? new J.SpecifiedObjectLayerFilter(NM) : new J.ObjectLayerFilter, bpf = new J.BroadPhaseLayerFilter; F.ray = (x, y, z, dx, dy, dz) => { const r = new J.RRayCast(R3(x, y, z), V3(dx, dy, dz)); col.Reset(); sys.GetNarrowPhaseQuery().CastRay(r, rs, col, bpf, sfl, bd, sf); J.destroy(r); return col.HadHit() ? col.mHit.mFraction : 1; };
  }
  F.step = dt => I.Step(dt, dt > .021 ? 2 : 1); return F;
}
