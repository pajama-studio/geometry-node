import * as T from 'three'
import { kit, addPart } from './joinery.js'
import { windTime } from './wind.js'
import { waterTint } from './day.js'
const { sin, cos, PI, abs, hypot } = Math
const tau = 2 * PI
const pine = 0x256364,
  tar = 0x25484e,
  iron = 0x364141,
  brass = 0xe5a440,
  milk = 0xffeac1,
  red = 0xb6422d,
  walnut = 0x75452b,
  oak = 0xc98a54
const sides = [-1, 1]
const palette = [0xe09d62, 0xbb7655, 0xcb8865, 0xdfab7d, 0xa5583a]

function shed({ box, part, rod }, raised) {
  const base = raised ? 2.42 : 0.19
  const tall = raised ? 1.94 : 2.64
  const roof = base + tall
  const span = raised ? 1.69 : 2.48
  const front = -4.24
  const wall = raised ? oak : red
  const border = raised ? 0xfee1a5 : milk
  const pitch = raised ? 0.43 : 0.61
  // Boards, ridge caps, divided lights, corner boards and deep eaves.
  if (!raised) box(0, base / 2, -6, 2 * span + 0.18, 0.32, 3.73, 0x92806b)
  box(0, base + tall / 2, -6, span * 2, tall, 3.5, wall)
  for (let i = -10; i <= 10; i++) {
    const x = (span * i) / 10,
      h = tall + (span - abs(x)) * Math.tan(pitch)
    part('timber', x, base + h / 2 + 0.006, -6, span * 0.093, h - 0.012, 3.54, wall, 0, 0, 0, 0.83 + 0.14 * cos(i * 32.7))
  }
  for (const side of sides) {
    const x = (side * (span + 0.34)) / 2,
      y = roof + (span - abs(x)) * Math.tan(pitch)
    const a = -side * pitch,
      length = (span + 0.36) / cos(pitch)
    box(x, y + 0.05, -6, length, 0.22, 4.46, tar, a)
    for (let i = -8; i <= 8; i++) box(x, y + 0.17, -6 + i * 0.26, length, 0.078, 0.058, pine, a)
    for (const z of [-3.74, -8.26]) box(x, y - 0.028, z, length, 0.16, 0.13, border, a)
    for (const z of [-4.18, -7.82]) box(side * span, base + tall / 2, z, 0.165, tall + 0.02, 0.17, border)
    for (let i = -6; i <= 6; i++) box(side * span, base + tall / 2, -6 + i * 0.259, 0.058, tall - 0.042, 0.04, wall)
    const u = side * span * 0.74,
      h = base + tall * 0.55
    box(u, h, front + 0.044, 0.89, 1.02, 0.12, border)
    box(u, h, front + 0.11, 0.74, 0.87, 0.055, 0x446061)
    for (const f of sides) {
      box(u + f * 0.175, h + 0.18, front + 0.143, 0.29, 0.35, 0.024, 0xfdb955)
      box(u + f * 0.175, h - 0.18, front + 0.143, 0.29, 0.3, 0.024, 0xe5873b)
    }
    box(u, h - 0.53, front + 0.13, 1, 0.094, 0.34, border)
  }
  box(0, roof + span * Math.tan(pitch) + 0.12, -6, 0.22, 0.17, 4.61, pine)
  box(0, roof - 0.035, front + 0.09, span * 2 + 0.21, 0.18, 0.14, border)
  if (raised) {
    box(0, base - 0.105, -6, 4.32, 0.22, 4.85, walnut)
    for (const side of sides) {
      for (const z of [-7.67, -4.27]) {
        box(side * 1.45, base / 2, z, 0.25, base - 0.038, 0.25, walnut)
        box(0, base / 2, z + side * 0.067, 3.62, 0.13, 0.125, oak, side * 0.605)
      }
      box(side * 0.34, base * 0.48, -3.38, 0.081, 2.6, 0.102, oak, 0, 0, -0.19)
    }
    // The porch rail is shared by the two side supports.
    for (let u = -3; u <= 3; u++) box(u * 0.645, base + 0.34, -3.56, 0.072, 0.8, 0.072, walnut)
    box(0, base + 0.69, -3.56, 4.2, 0.085, 0.1, border)
    for (let i = 0; i < 9; i++) box(0, 0.2 + i * 0.26, -3.18 - 0.05 * i, 0.78, 0.069, 0.095, border)
    box(0, base + 0.81, -4.15, 0.88, 1.68, 0.07, pine)
    box(0, base + 1.15, -4.1, 0.61, 0.58, 0.07, brass)
    rod(1.28, roof + 1, -6, 0.12, 2.45, 0.12, walnut)
    box(1.28, roof + 2.14, -6, 0.88, 0.14, 0.21, red)
    box(1.28, roof + 1.84, -6, 0.51, 0.12, 0.2, milk)
  } else {
    for (const sign of sides) {
      const x = 0.555 * sign
      box(x, 1.3, -4.08, 1.09, 2.17, 0.12, 0x8e2c21)
      box(x, 1.3, -4.01, 2.29, 0.112, 0.064, milk, sign * 1.127)
      box(x, 1.3, -3.966, 2.29, 0.112, 0.054, milk, -sign * 1.127)
      for (const t of sides) box(x + 0.502 * t, 1.3, -3.97, 0.09, 2.21, 0.07, milk)
      box(x, 2.38, -4, 1.10, 0.117, 0.11, milk)
      rod(sign * 0.19, 1.24, -3.89, 0.117, 0.102, 0.117, brass, 0, 0, PI / 2)
    }
    box(0, 0.08, -3.88, 2.61, 0.18, 0.54, 0xcdbba7)
    box(0, 3.48, -4.14, 1, 0.92, 0.12, milk)
    for (let i = 0; i < 6; i++) box(0, 3.17 + 0.127 * i, -4.06, 0.81, 0.11, 0.07, pine, 0, 0, 0.35)
    box(-1.52, 4.12, -6.67, 0.41, 1.68, 0.47, 0xb75b39)
    box(-1.52, 4.92, -6.67, 0.58, 0.21, 0.62, milk)
  }
}
function harvest(k, rng, terrain, isle) {
  const { box, part, rod } = k
  for (const s of sides) {
    for (let row = 0; row < 10; row++) {
      const x = s * (2.65 + row * 0.75)
      for (let j = 0; j < 38; j++) {
        const z = 2.52 + j * 0.34 + rng() * 0.15,
          u = x + 0.14 * (rng() - 0.5)
        if (
          isle.lots.some(
            (l) => l.asset <= 16 && hypot(l.at[0] - isle.center[0] - u, l.at[1] - isle.center[1] - z) < 3.87,
          )
        )
          continue
        const h = terrain(u, z)
        if (s === 1) {
          const hue = row % 2 ? 0x83a040 : 0x668034
          for (const a of [-0.8, 0, 0.8])
            part('leaf', u + a * 0.16, h + 0.154, z, 0.22, 0.39, 0.26, hue, -a, 0, 0, 0.75 + 0.52 * rng())
          if (j % 3 === 0) part('pot', u, h + 0.195, z + 0.14, 0.365, 0.32, 0.35, 0xe68728)
        } else
          for (let n = 0; n < 3; n++) {
            const v = u + rng() * 0.51 - 0.25,
              height = 0.48 + 0.27 * rng()
            part('timber', v, h + height * 0.45, z, 0.025, height, 0.026, 0xc99840)
            part(
              'grain',
              v,
              h + height,
              z,
              0.112,
              0.351,
              0.122,
              0xffc343,
              -0.22 + rng() * 0.43,
              0,
              0,
              0.7 + 0.54 * rng(),
            )
          }
      }
    }
    for (let i = 0; i <= 7; i++) {
      const x = s * (2.1 + 1.52 * i)
      box(x, 0.45, 1.85, 0.14, 0.91, 0.14, walnut)
      if (i < 7) for (const h of [0.31, 0.69]) box(x + 0.76 * s, h, 1.85, 1.47, 0.12, 0.08, oak)
    }
  }
  for (let i = 0; i < 5; i++) {
    const x = 2.01 + 0.22 * (i % 3),
      h = 0.26 + Math.floor(i / 3) * 0.39
    rod(x, h, -3.69, 0.196, 0.31, 0.196, 0xc77720)
    rod(x, h + 0.17, -3.69, 0.22, 0.062, 0.22, red)
    rod(x, h, -3.69, 0.202, 0.117, 0.202, milk)
  }
}
function trestle(k, parent, rng) {
  const { box, rod, part } = k
  // Wooden millrace on stone feet. The buckets and their brass studs
  // turn around a single axle driven by the shared simulation time.
  for (const s of sides) {
    box(0, 3.86, -6 + s * 0.49, 14, 0.58, 0.19, walnut)
    box(0, 4.13, -6 + s * 0.49, 14.28, 0.105, 0.22, oak)
    for (const x of [-5.7, -2.35, 2.35, 5.7]) {
      box(x, 1.85, -6 + s * 0.49, 0.25, 3.7, 0.24, walnut)
      box(x, 0.36, -6 + s * 0.49, 0.61, 0.73, 0.55, 0xc09672)
      for (const a of sides) box(x + 0.49 * a, 3, -6 + s * 0.49 + a * 0.057, 1.61, 0.16, 0.108, oak, 0.77 * a)
    }
  }
  for (let j = 0; j < 28; j++) box(j * 0.5 - 6.75, 3.62, -6, 0.48, 0.11, 1.21, oak)
  box(0, 3.99, -6, 13.95, 0.09, 0.87, 0x56a4a5)
  rod(0, 1.96, -5.25, 0.32, 2.6, 0.32, iron, 0, 0, PI / 2)
  const wheel = kit(parent)
  for (const s of sides) {
    wheel.part('rim', 0, 0, s * 0.385, 3.43, 3.43, 3.57, 0x81391f)
    wheel.part('rim', 0, 0, s * 0.39, 3.19, 3.19, 2.65, oak)
    // Each radial spoke shoulders into the hub and the inner rim.
    for (let i = 0; i < 16; i++) {
      const a = (i * PI) / 8
      wheel.box(0.9605 * cos(a), 0.9605 * sin(a), s * 0.31, 1.273, 0.118, 0.125, 0xab5429, a)
    }
  }
  for (let i = 0; i < 24; i++) {
    const a = (i * tau) / 24
    wheel.box(cos(a) * 1.64, sin(a) * 1.64, 0, 0.35, 0.096, 1.03, 0xb16335, a + 0.16)
    wheel.rod(cos(a) * 1.55, sin(a) * 1.55, 0.46, 0.105, 0.08, 0.105, brass, 0, 0, PI / 2)
  }
  wheel.rod(0, 0, 0, 0.69, 1.24, 0.69, walnut, 0, 0, PI / 2)
  wheel.rod(0, 0, 0.68, 0.38, 0.13, 0.38, brass, 0, 0, PI / 2)
  wheel.mount((m, t) => {
    m.position.set(0, 1.96, -4.68)
    m.rotation.z = -t * 0.39
  })
  for (let i = 0; i < 100; i++) {
    const x = 3.2 * (rng() - 0.5)
    part('stone', x, 0.05, -4 + rng() * 0.74, 0.18, 0.13, 0.26, 0x9bcfc2, 0, i, 0, rng() + 0.38)
  }
}
function shorePool(k, parent, rng) {
  const { box, part, rod } = k
  const water = addPart(
    parent,
    new T.Mesh(
      new T.CircleGeometry(1, 100),
      new T.ShaderMaterial({
        uniforms: { seconds: windTime, tint: waterTint },
        vertexShader: `varying vec2 p; void main(){p = position.xy;gl_Position = projectionMatrix * modelViewMatrix * vec4(position,1.);}`,
        fragmentShader: `uniform float seconds;uniform vec3 tint; varying vec2 p;
      void main(){
        float r=length(p)+.014*sin(p.x*23.+sin(10.*p.y))+.011*cos(21.*p.y-12.*p.x);
        float a=sin(185.*p.y+seconds*1.75+1.1*sin(18.*p.x+seconds*.6));
        float b=sin(p.x*52.+p.y*119.-seconds*.8);
        float foam=smoothstep(.81,.83,r+.006*a)*(1.-smoothstep(.84,.856,r+.007*b));
        vec3 lake=mix(vec3(.048,.445,.53),vec3(.33,.81,.75),smoothstep(.15,.86,r));
        lake+=.036*a+.023*b+(.33*smoothstep(1.8,1.97,a+b)+.32*foam);
        lake=mix(lake,vec3(.95,.935,.805),smoothstep(.86,.92,r));
        gl_FragColor=vec4(lake*tint,1.);
        #include <tonemapping_fragment>
        #include <colorspace_fragment>
      }`,
      }),
    ),
  )
  water.rotation.x = -PI / 2
  water.scale.set(19.6, 14.24, 1)
  water.position.set(0, 0.024, -17)
  for (let i = 0; i < 470; i++) {
    const a = tau * rng(),
      r = 0.93 + 0.11 * rng(),
      h = 0.1 + rng() ** 4 * 0.45
    part(
      'stone',
      cos(a) * r * 19.6,
      h * 0.24,
      -17 + sin(a) * 14.24 * r,
      h * 1.5,
      h,
      h * 1.36,
      0xfff7df,
      0.3,
      i,
      0,
      0.88 + 0.2 * rng(),
    )
  }
  // Hand-painted tide staff, seven bands, with a wind vane.
  for (const x of [-1.36, 1.36]) {
    rod(x, 1.05, -5.64, 0.21, 2.25, 0.21, walnut)
    for (let j = 0; j <= 2; j++) rod(x, 1.48 + j * 0.08, -5.64, 0.234, 0.056, 0.234, oak)
  }
  for (let i = 0; i < 7; i++) {
    box(0, 0.27 + i * 0.51, -5.76, 0.53, 0.513, 0.25, i % 2 ? milk : red)
    for (let n = 0; n < 5; n++)
      box(0.16, 0.082 + i * 0.51 + n * 0.1, -5.631, n ? 0.16 : 0.32, 0.028, 0.02, iron)
  }
  box(0, 3.68, -5.75, 0.86, 0.17, 0.64, tar)
  part('glass', 0, 3.95, -5.75, 0.49, 0.48, 0.46, brass)
  box(0, 4.25, -5.75, 0.76, 0.13, 0.72, tar)
  for (const s of sides) box(s * 0.7, 1.05, -5.75 + s * 0.063, 2.3, 0.15, 0.118, walnut, s * 0.9)
  for (let i = 0; i < 11; i++)
    box(0, 0.12, -3.05 - i * 0.39, 3.24, 0.18, 0.36, oak, 0, 0, 0, 0.8 + 0.21 * rng())
}

function line(k, models, isle, rng) {
  const { box, part, rod } = k
  const [cx, cz] = isle.center,
    origin = Math.round(cx / 96) * 96 - cx,
    z = Math.round(cz / 96) * 96 - cz - 9
  const tile = Math.round(cx / 96)
  const left = tile === 4 ? -15 : -48,
    right = tile === 25 ? 36 : 48
  for (let x = left; x < right; x += 3) {
    const u = origin + x
    if (tile === 4 && x === 15) continue
    models.fit('rail/Straight', u + 1.5, z, 3, 0, 1, -0.05)
    for (const a of sides) box(u + 1.5, 0.087, z + 0.47 * a, 2.994, 0.038, 0.062, 0x824929)
    for (let j = 0; j < 7; j++) {
      part(
        'stone',
        u + rng() * 3,
        0.03,
        z + (rng() > 0.5 ? 1 : -1) * (0.53 + rng() * 0.43),
        0.27,
        0.15,
        0.23,
        0x938672,
        0,
        rng() * 3,
      )
    }
  }
  if (tile === 4) {
    for (const [i, m] of ['Pine', 'Post', 'Saloon', 'Milk'].entries())
      models.fit('rail/' + m, (i - 1) * 2.64, z, 2.49, 0, 3, 0.092)
    models.fit('rail/Juniper-Halt', -10.45, z - 4.18, 6.64, 0, 6, -0.043)
    models.fit('rail/Baggage-shelf', -8.36, z - 1.4, 1.7, 0.05)
    models.fit('rail/Suitcase', -1.19, -4.26, 0.83, 0.2)
    models.fit('lake/Platform-Clock', 3.52, -4.54, 1.54, 0, 2.72)
    // Where the service ended, only sleepers, vines and the two
    // snapped halves of the last rail are left.
    for (let i = 0; i < 10; i++) box(10.62 + i * 0.46, 0.039, z, 0.14, 0.1, 1.26, walnut, 0, 0.14 * sin(i))
    for (let j = 0; j < 18; j++) {
      const q = -6.7 + j * 0.36
      for (let n = 0; n < 11; n++) {
        const y = 0.18 + ((0.34 + 0.36 * sin(j * 0.72) + 0.26 * rng()) * n) / 10
        part(
          'leaf',
          q + 0.23 * rng(),
          y,
          z + 0.67 + 0.14 * rng(),
          0.22,
          0.17,
          0.238,
          n % 3 ? 0x4b7936 : 0x95a734,
          rng() * 3,
        )
      }
    }
    for (const side of sides)
      box(-4.05, 0.26, z + side * 0.48, 1.25, 0.09, 0.105, 0x974a25, side * 0.21, 0.18)
  } else {
    // Platform shelter beside the line, with an unobstructed right of way.
    const side = z < -6 ? 1 : -1
    const zz = -6 + side * 1.8
    for (const u of sides) box(2 * u, 1.39, zz, 0.18, 2.83, 0.17, walnut)
    box(0, 2.9, zz, 5.61, 0.22, 2.74, tar)
    models.fit('rail/Park-bench', 0, zz, 2.25)
  }
  const x = tile === 4 ? -3.88 : 2.64
  box(x, 1.98, -4.27, 0.18, 4, 0.18, tar)
  box(x - 0.59, 3.32, -4.27, 1.49, 0.31, 0.13, red, -0.2)
  box(x - 0.98, 3.39, -4.19, 0.26, 0.3, 0.075, milk, -0.2)
  box(x, 3.99, -4.27, 0.54, 0.63, 0.41, iron)
  part('glass', x, 4, -4.045, 0.316, 0.338, 0.09, brass)
  box(x, 4.37, -4.24, 0.71, 0.118, 0.61, tar)
  for (let i = 0; i < 10; i++) box(x, 0.42 + i * 0.26, -4.1, 0.45, 0.048, 0.094, brass)
  for (let i = 0; i < 200; i++) {
    const u = -5 + rng() * 9
    const y = 0.035 + Math.pow(rng(), 2) * 0.37
    part(
      'grain',
      u,
      y,
      z + 0.69 + rng() * 0.47,
      0.16,
      y * 2.5,
      0.13,
      i % 2 ? 0x879638 : 0xc7af4b,
      rng() - 0.5,
    )
  }
}
export function country(parent, models, isle, rng, terrain, brush) {
  const {
    province: land,
    center: [cx, cz],
  } = isle
  const k = kit(parent)
  const { box, part, rod } = k
  parent.userData.groundHeight = terrain
  const hero = { farm: [186, -91], fir: [197, -195], glen: [291, -188], salt: [385, -198], rail: [388, -99] }[
    land
  ]
  const unique = cx === hero[0] && cz === hero[1]
  const prop = (key, x, z, w, h = 7, turn = 0, drop = 0) =>
    models.fit(key, x, z, w, turn, h, terrain(x, z) - drop)
  if (land === 'salt') shorePool(k, parent, rng)
  if (land === 'rail') line(k, models, isle, rng)
  if (land === 'farm') harvest(k, rng, terrain, isle)
  if (unique) {
    if (land === 'glen') {
      trestle(k, parent, rng)
      spillway(k, parent, rng)
    }
    if (land === 'salt') saltworks(k, parent, rng)
    if (land === 'farm' || land === 'fir') shed(k, land === 'fir')
    if (land === 'fir') {
      for (let j = 0; j < 3; j++)
        for (let i = 0; i < 4 - j; i++) {
          const x = -2.24 + 0.29 * (i + j * 0.5),
            y = 0.16 + j * 0.26
          rod(x, y, -3.7, 0.29, 1.56, 0.29, walnut, 0, 0, PI / 2)
          rod(x, y, -2.91, 0.25, 0.035, 0.25, oak, 0, 0, PI / 2)
          rod(x, y, -2.88, 0.12, 0.026, 0.12, 0xac6336, 0, 0, PI / 2)
        }
    }
    if (land === 'farm') {
      prop('qb/Handcart', -1.92, -3.21, 1.38, 1.6, -0.32)
      prop('qb/Orchard-crates', 2.72, -4.52, 1.14, 0.82, 0.12)
    }
    parent.userData.lightHeight = { fir: 5.48, farm: 4.62, salt: 4, rail: 2.34, glen: 4.17 }[land]
  } else if (land !== 'salt' && land !== 'rail') {
    const house = {
      farm: ['lake/Rose-Cottage', 'rail/Tea-House', 'market/Flower-House'],
      fir: ['house/05-*', 'house/04-*'],
      glen: ['bell/Engine-Hall', 'wheel/Cycle-Works'],
    }[land]
    parent.userData.lightHeight = prop(house[isle.tower % house.length], 0, -6, 5.81, 6.5) * 0.83
  } else parent.userData.lightHeight = 4
  prop('qb/Gaslight', land === 'rail' ? 2.49 : -2.69, -2.46, 0.64, 3.1)
  prop('light/H48-Hill-Signpost', 2.97, -2.62, 1.21, 1.88, 0.3)
  const trees = {
    farm: [10, 11, 12, 13, 14, 17],
    fir: [50, 51, 52, 53, 54, 55, 59],
    glen: [43, 30, 35, 70, 71],
    salt: [47, 43, 70],
    rail: [31, 33, 40, 49, 72],
  }[land]
  for (const l of isle.lots) {
    if (!l.asset) continue
    const x = l.at[0] - cx,
      z = l.at[1] - cz,
      h = terrain(x, z),
      big = l.asset <= 16
    if (unique && land === 'rail' && x === -10 && z === -6) continue
    if (land === 'glen' && (big || l.asset >= 39 || (abs(x) > 13 && rng() < 0.48))) {
      const width = big ? 6.85 : 1.92,
        H = big ? (z < 0 ? 6.35 : 3.8) + rng() * 1.47 : 1.91 + rng()
      part('cliff', x, h + H * 0.41, z, width, H, width * 0.97, 0xffffff, 0, rng() * tau)
      if (big) {
        for (let j = 0; j < 12; j++) {
          const a = (tau * j) / 12,
            r = 2.91 + rng() * 0.48
          const dx = x + r * cos(a),
            dz = z + r * sin(a)
          part('stone', dx, terrain(dx, dz) + 0.18, dz, 1.52, 0.85 + rng(), 1.38, palette[j % 5], 0.41, a)
          if (j % 3 === 0) brush.cluster(dx, dz, 1.14, false)
        }
        for (let j = 0; j < 18; j++) {
          const a = (tau * j) / 18
          part(
            'leaf',
            x + cos(a) * 1.98,
            h + H * 0.856,
            z + sin(a) * 1.98,
            1.21,
            0.95,
            1.25,
            j % 2 ? 0x73843a : 0x9aab46,
            0.24,
            a,
          )
        }
        models.fit('grove/71', x, z, 2.89, rng() * tau, 3.62, h + H * 0.87)
      }
      continue
    }
    if (land === 'salt' && (big || rng() < 0.72)) {
      const m = big ? 3.71 : 1.31
      for (let i = 0; i < (big ? 22 : 6); i++)
        part(
          'stone',
          x + (rng() - 0.5) * m,
          h,
          z + (rng() - 0.5) * m,
          m * 0.65,
          m * (0.38 + rng() * 0.66),
          m * 0.72,
          0xfff1d9,
          0.29 * rng(),
          tau * rng(),
          0,
          0.72 + rng() * 0.32,
        )
      continue
    }
    if (l.asset >= 39 && land !== 'fir') {
      brush.cluster(x, z, 1.21, true)
      continue
    }
    const tall = land === 'fir'
    const tree = (x, z, w) =>
      prop(
        'grove/' + trees[Math.floor(rng() * trees.length)],
        x,
        z,
        w,
        tall ? 9.34 : 5.48,
        rng() * tau,
        0.067,
      )
    if (big && land === 'farm' && z > 0) {
      // Bound sheaves sit on the original solid orchard plots.
      for (let i = 0; i < 5; i++) {
        const a = x + (i % 3) * 1.48 - 1.5,
          b = z + Math.floor(i / 3) * 1.44
        rod(a, 0.68, b, 1.382, 1.456, 1.382, 0xd89541, PI / 2)
        for (const side of sides) rod(a + side * 0.41, 0.68, b, 1.412, 0.05, 1.412, walnut, PI / 2)
      }
      prop('market/Stand-Honey', x, z - 1.8, 2.98, 3)
    } else if (big) {
      tree(x, z, tall ? 4.85 : 4.15)
      for (let j = 0; j < (tall ? 5 : 2); j++) {
        const a = j * (tall ? tau / 5 : PI) + 0.31
        tree(x + cos(a) * 2.26, z + sin(a) * 2.26, 2.46 + rng())
      }
    } else tree(x, z, (tall ? 3 : 2.55) + rng() * 1.59)
    brush.cluster(x, z, big ? 1.62 : 0.57, false)
  }
  brush.draw()
  k.mount()
}

// Salt pans dry in the shallows. The pump spins on the same clock as
// the gusts in the grass, so the blades don't reset at a tile boundary.
function saltworks(k, parent, rng) {
  const { box, part, rod } = k
  for (let i = 0; i < 3; i++)
    for (let j = 0; j < 3; j++) {
      const x = 4.67 + i * 2.55,
        z = -6.49 - j * 2.28 - i * 0.69
      box(x, 0.118, z, 2.51, 0.16, 2.25, 0x906846)
      box(x, 0.206, z, 2.29, 0.05, 2.02, [0x62b4ae, 0xf2c1ad, 0xf2e6c1][(i + j) % 3])
      for (const s of sides)
        for (const t of sides) rod(x + s * 1.18, 0.196, z + t * 1.03, 0.109, 0.47, 0.109, walnut)
      if ((i + j) % 3 === 2)
        for (let m = 0; m < 68; m++) {
          const r = rng() * 0.85,
            a = tau * rng()
          part(
            'stone',
            x + r * sin(a),
            0.22 + (0.9 - r) * 0.53,
            z + r * cos(a),
            0.34,
            0.42,
            0.37,
            milk,
            0,
            a,
            0,
            0.94 + 0.27 * rng(),
          )
        }
    }
  const x = -5.1,
    z = -7.2
  for (const s of sides) {
    box(x + s * 0.63, 2.38, z, 0.21, 4.96, 0.2, walnut, s * 0.177)
    for (let j = 0; j < 3; j++) box(x, j + 1, z + s * 0.056, 1.99 - j * 0.26, 0.115, 0.104, oak, s * 0.65)
  }
  box(x, 4.71, z, 0.72, 0.64, 0.75, red)
  const blades = kit(parent)
  blades.part('rim', 0, 0, 0, 2.94, 2.94, 1.67, tar)
  for (let j = 0; j < 12; j++) {
    const a = (j * tau) / 12
    blades.box(0.816 * cos(a), 0.816 * sin(a), 0, 1.262, 0.055, 0.06, iron, a)
    blades.box(1.22 * cos(a), 1.22 * sin(a), 0.053, 0.84, 0.33, 0.07, j % 3 ? milk : red, a + 0.11)
  }
  blades.rod(0, 0, 0.14, 0.48, 0.32, 0.48, brass, 0, 0, PI / 2)
  blades.mount((m, t) => {
    m.position.set(x, 4.67, z + 0.55)
    m.rotation.z = -t * 0.81 - 0.28 * sin(t * 0.59)
  })
  for (let j = 0; j < 12; j++) box(-1.76 - 0.36 * j, 0.125, -6, 0.33, 0.128, 1.51, oak)
}
function spillway(k, parent, rng) {
  const { part, box, rod } = k
  box(0, 0.041, -4.63, 4.49, 0.08, 2.36, 0x438e89)
  for (const sign of sides) box(sign * 2.26, 0.127, -4.63, 0.18, 0.25, 2.45, walnut)
  box(0, 0.12, -3.42, 4.64, 0.29, 0.169, oak)
  for (let i = 0; i < 13; i++) {
    // Stratify the streams without changing the sequence for the next prop.
    const u = 1.745 + 0.122 * (i % 4) + 0.038 * rng()
    rod(u, 1.86, -5.045 + 0.129 * Math.floor(i / 4) + rng() * 0.046, 0.078, 3.64, 0.067, i % 3 ? 0x68bcb8 : 0xd3f1dc)
  }
  box(1.91, 3.67, -5.27, 0.75, 0.115, 1.41, walnut)
  for (let j = 0; j < 42; j++) {
    const a = rng() * tau,
      r = rng() * 0.5
    part('stone', 1.85 + r * cos(a), 0.19, -4.38 + r * sin(a), 0.26, 0.21, 0.23, 0xe6ffed)
  }
  const drops = addPart(
    parent,
    new T.InstancedMesh(
      new T.IcosahedronGeometry(0.049, 0),
      new T.MeshStandardMaterial({ color: 0xd9fff6 }),
      62,
    ),
  )
  const m = new T.Matrix4()
  drops.userData.tick = (t) => {
    for (let j = 0; j < drops.count; j++) {
      const f = (j * 0.417 + t * 1.18) % 1
      drops.setMatrixAt(
        j,
        m
          .makeScale(0.64, 1 + f * 3, 0.68)
          .setPosition(1.91 + sin(j) * 0.24, 3.72 - 3.58 * f * f, -4.56 - 0.16 * cos(j) - 0.26 * f),
      )
    }
    drops.instanceMatrix.needsUpdate = true
  }
  drops.boundingSphere = new T.Sphere(new T.Vector3(2, 2, -4.6), 2.6)
  part('glass', -2.39, 2.39, -5.29, 0.29, 0.37, 0.24, brass)
  box(-2.39, 2.62, -5.29, 0.45, 0.092, 0.44, tar)
}
