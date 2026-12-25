type Point = [f32; 2];
use std::f32::consts::TAU;

pub const GENERATOR: u32 = 1;
pub const SEED: u32 = 0xb311_2026;
pub const SIZE: f32 = 96.;
pub const LIMIT: i32 = 128;
pub type Key = (i32, i32);
pub fn cell([x, z]: Point) -> Key {
    (
        (x / SIZE + 0.5).floor() as i32,
        (z / SIZE + 0.5).floor() as i32,
    )
}
pub fn inside((i, j): Key) -> bool {
    (-LIMIT..=LIMIT).contains(&i) && (-LIMIT..=LIMIT).contains(&j)
}

#[derive(Clone, Debug, PartialEq)]
pub struct Lot {
    pub at: Point,
    pub asset: u8,
    pub radius: f32,
}
#[derive(Clone, Debug, PartialEq)]
pub struct Island {
    pub center: Point,
    pub upland: Option<[Vec<f32>; 4]>,
    pub province: Option<&'static str>,
    pub coast: [f32; 32],
    pub lots: Vec<Lot>,
    pub tower: u8,
    pub biome: u8,
}
fn mix(mut i: u32) -> u32 {
    i ^= i >> 16;
    i = i.wrapping_mul(0x7feb352d);
    i ^= i >> 15;
    i = i.wrapping_mul(0x846ca68b);
    i ^ (i >> 16)
}
pub fn generate((i, j): Key) -> Island {
    let mut state = mix(SEED ^ mix(i as u32) ^ mix((j as u32).wrapping_add(1709)));
    let mut roll = |n| {
        state = state.wrapping_add(0x9e3779b9);
        mix(state) % n
    };
    let center = [
        i as f32 * SIZE + roll(13) as f32 - 6.,
        j as f32 * SIZE + roll(13) as f32 - 6.,
    ];
    let tower = 1 + roll(100) as u8;
    let biome = roll(4) as u8;
    let size = 24. + roll(7) as f32;
    let phase = roll(1000) as f32 * 0.01;
    let coast = std::array::from_fn(|k| {
        let a = k as f32 * TAU / 32.;
        size + 3. * (2. * a + phase).sin() + 2. * (5. * a - phase).cos() + roll(4) as f32
    });
    let mut isle = Island {
        center,
        coast,
        upland: None,
        province: None,
        tower,
        biome,
        lots: Vec::new(),
    };
    // Keep a clear cross between the four beaches. The tower stands north of the crossing.
    isle.lots.push(Lot {
        at: [center[0], center[1] - 6.],
        asset: 0,
        radius: 3.4,
    });
    for sx in [-1., 1.] {
        for sz in [-1., 1.] {
            let at = [
                center[0] + sx * (7. + roll(4) as f32),
                center[1] + sz * (6. + roll(4) as f32),
            ];
            if roll(5) != 0 {
                isle.lots.push(Lot {
                    at,
                    asset: 1 + roll(16) as u8,
                    radius: 3.9,
                })
            }
        }
    }
    for _ in 0..135 {
        let x = roll(69) as f32 - 34.;
        let z = roll(69) as f32 - 34.;
        let at = [center[0] + x, center[1] + z];
        if x.abs() < 2.4 || z.abs() < 2.4 || isle.inland(at) < 1.4 {
            continue;
        }
        let rock = roll(6) == 0;
        let asset = if rock {
            39 + roll(6) as u8
        } else {
            24 + 3 * ((biome + u8::from(roll(4) == 0)) % 4) + roll(3) as u8
        };
        let radius = if rock { 1.1 } else { 0.62 };
        if isle
            .lots
            .iter()
            .all(|b| (at[0] - b.at[0]).hypot(at[1] - b.at[1]) > radius + b.radius + 1.7)
        {
            isle.lots.push(Lot { at, asset, radius });
        }
    }
    if mainland((i, j)) {
        let edges = upland((i, j));
        for _ in 0..120 {
            let (u, v) = (roll(89) as f32 - 44., roll(89) as f32 - 44.);
            let at = [i as f32 * SIZE + u, j as f32 * SIZE + v];
            if u.abs().min(v.abs()) < 4.
                || u.hypot(v) < 35.
                || margin(at, &edges) < 3.5
                || (at[0] - center[0]).abs() < 3.
                || (at[1] - center[1]).abs() < 3.
            {
                continue;
            }
            if isle
                .lots
                .iter()
                .all(|b| (at[0] - b.at[0]).hypot(at[1] - b.at[1]) > 4.8)
            {
                isle.lots.push(Lot {
                    at,
                    asset: 24 + roll(12) as u8,
                    radius: 0.62,
                });
            }
        }
        // Only retire lots. Never place a new blocker under an existing save.
        let land = province(i, j);
        isle.province = land;
        isle.lots.retain(|lot| {
            if lot.asset == 0 {
                return true;
            }
            let x = lot.at[0] - center[0];
            let z = lot.at[1] - center[1];
            match land {
                Some("salt") => (x / 21.).hypot((z + 17.) / 16.) > 1.0,
                Some("rail") => (lot.at[1] - j as f32 * SIZE + 9.).abs() > lot.radius + 1.1,
                Some("farm") => !(x.abs() < 16. && z > 2. && z < 19. && lot.asset > 16),
                _ => true,
            }
        });
        isle.upland = Some(edges);
    }
    isle
}
impl Island {
    pub fn inland(&self, [x, z]: Point) -> f32 {
        if let Some(edges) = &self.upland {
            return margin([x, z], edges);
        }
        let x = x - self.center[0];
        let z = z - self.center[1];
        let f = z.atan2(x).rem_euclid(TAU) * 32. / TAU;
        let i = f.floor() as usize;
        self.coast[i % 32] * (1. - f.fract()) + self.coast[(i + 1) % 32] * f.fract() - x.hypot(z)
    }
    pub fn clear(&self, [x, z]: Point) -> bool {
        self.lots
            .iter()
            .all(|l| (l.at[0] - x).hypot(l.at[1] - z) > l.radius)
    }
}
pub struct Region {
    pub west: i32,
    pub north: i32,
    pub width: i32,
    pub height: i32,
}
pub static REGION: std::sync::LazyLock<Region> = std::sync::LazyLock::new(||Region{west:2,north:-23,width:24,height:24});
pub fn mainland((i, j): Key) -> bool {
    let r = &*REGION;
    (r.west..r.west + r.width).contains(&i) && (r.north..r.north + r.height).contains(&j)
}
// The route in the south-west folds the five wider landscapes into a
// single walk. Away from it, broad connected bands follow the watershed.
fn province(i: i32, j: i32) -> Option<&'static str> {
    match (i, j) {
        (2 | 3, 0) => None,
        (2 | 3, -1) => Some("farm"),
        (2, -2) => Some("fir"),
        (3, -2) => Some("glen"),
        (4, -2) => Some("salt"),
        (_, -1) => Some("rail"),
        _ => {
            let ridge = 11. + (j as f32 * 0.46).sin() * 3.;
            let x = i as f32;
            Some(if (x - ridge).abs() < 2.1 {
                "glen"
            } else if x > ridge && j > -17 {
                "salt"
            } else if j < -8 || (j < -3 && i <= 5) {
                "fir"
            } else {
                "farm"
            })
        }
    }
}
fn upland((i, j): Key) -> [Vec<f32>; 4] {
    let r = &*REGION;
    // Left, top, right and bottom inset samples. Adjacent tiles agree on
    // endpoints including along the negative axis. Empty = no sea here.
    std::array::from_fn(|k| {
        let border = [
            i == r.west,
            j == r.north,
            i == r.west + r.width - 1,
            j == r.north + r.height - 1,
        ][k];
        if !border {
            return Vec::new();
        }
        let n = if k % 2 == 0 { j } else { i };
        (0..=16)
            .map(|t| {
                let a = (n * 16 + t) as f32;
                6.4 + 2.4 * (a * 0.37 + k as f32).sin()
                    + 1.3 * (a * 0.93).cos()
                    + 0.7 * (2.2 * a).sin()
            })
            .collect()
    })
}
pub fn margin(p: Point, edges: &[Vec<f32>; 4]) -> f32 {
    let (i, j) = cell(p);
    let [x, z] = [p[0] - SIZE * i as f32 + 48., p[1] - SIZE * j as f32 + 48.];
    let mut d = 96f32;
    for (k, row) in edges.iter().enumerate() {
        if row.is_empty() {
            continue;
        }
        let t = (if k % 2 == 0 { z } else { x }) / 6.;
        let n = (t.floor() as usize).min(15);
        let v = row[n] + (row[n + 1] - row[n]) * (t - n as f32);
        d = d.min([x, z, 96. - x, 96. - z][k] - v);
    }
    d
}

use std::io::Write;
fn main(){
 let mut out=std::io::BufWriter::new(std::io::stdout());
 for i in -LIMIT..=LIMIT {for j in -LIMIT..=LIMIT{
  if (i,j)==(0,0)||!inside((i,j)){continue;}
  let island=generate((i,j));
  let mut store=|a:f32|out.write_all(&a.to_le_bytes()).unwrap();
  for f in island.center{store(f)}
  store(island.tower as f32);store(island.biome as f32);store(island.lots.len() as f32);
  for f in island.coast{store(f)}
  for lot in island.lots{store(lot.at[0]);store(lot.at[1]);store(lot.radius);store(lot.asset as f32);}
  store(match island.province{None=>0.,Some("farm")=>1.,Some("fir")=>2.,Some("glen")=>3.,Some("salt")=>4.,Some("rail")=>5.,_=>panic!()});
  if let Some(edges)=island.upland{
    store(1.);for row in edges {store(row.len() as f32);for item in row{store(item)}}
  }else{store(0.);}
 }}
}
