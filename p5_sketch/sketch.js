let r = 1;
// let L = 400*r;
let v = 0.03;
let dt = 1;
let N = 300;
let rho = 8;
let L = Math.sqrt(N/rho);
let eta = 2.5;
let S;
let arrowLen = 2;

let particles = [];

let va_text;
let etaSlider;
// let dt = 0.03;
// let r = 10;

// let s = 400;

function setup() {
  createCanvas(600,600);
  angleMode(RADIANS);
  for (let i=0; i<N; i++) {
    let randomX = random(0,L);
    let randomY = random(0,L);
    let randomTheta = random(0,2*PI);
    particles.push(new Particle(randomX,randomY,v,randomTheta));
  }

  S = width/L;
  va_text = createDiv('η = NA, v_a = NA');
  etaSlider = createSlider(0, 2*PI, eta, 0.05);
}

function draw() {
  eta = etaSlider.value();
  background(0);
  for (let p of particles) {
    p.getNeighboursAvgAngle();
  }
  for (let p of particles) {
  p.show();
  p.update();
  }
  let vx = 0;
  let vy = 0;
  for (let p of particles) {
    vx += p.vel.x;
    vy += p.vel.y;
  }
  let va = ((vx**2 + vy**2)**0.5)/(N*v);
  va_text.html(`η = ${eta.toFixed(2)},   v_a = ${va.toFixed(2)}`);
  // va_text.html(`v_a = ${round(va,1)}`);
}