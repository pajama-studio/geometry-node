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
    isle
}
impl Island {
    pub fn inland(&self, [x, z]: Point) -> f32 {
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
 }}
}
