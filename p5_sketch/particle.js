class Particle {
  constructor(x,y,v,theta) {
    this.x=x;
    this.y=y;
    this.v=v;
    this.theta=theta;
    this.nextTheta = 0;

    this.vel = createVector(this.v*cos(this.theta),this.v*sin(this.theta))
    this.tail = createVector(this.x,this.y);
    this.tip = p5.Vector.add(this.tail, p5.Vector.mult(this.vel, arrowLen));
    // this.tip = p5.Vector.add(this.tail,this.vel);
  }

  show() {
    noFill();
    stroke(255);
    strokeWeight(2);
    
    // p5.Vector.mult(this.vel, dt)
    line(this.tail.x*S,this.tail.y*S,this.tip.x*S,this.tip.y*S);
    push();
    strokeWeight(4);
    stroke('red');
    point(p5.Vector.mult(this.tip, S));
    pop();
  }

  update() {
    this.theta = this.nextTheta + random(-eta/2,eta/2);
    this.vel = createVector(this.v*cos(this.theta),this.v*sin(this.theta));
    this.tail.add(p5.Vector.mult(this.vel, dt))
    this.tail.x = (this.tail.x + L) % L;
    this.tail.y = (this.tail.y + L) % L;
    this.tip = p5.Vector.add(this.tail, p5.Vector.mult(this.vel, arrowLen));
    // this.tip = p5.Vector.add(this.tail,this.vel);
  }

  getNeighboursAvgAngle() {
    let totalSin = 0;
    let totalCos = 0;
    let validNeighbours = 0;
    for (let p of particles) {
      let dx = this.tail.x - p.tail.x;
      let dy = this.tail.y - p.tail.y;
      dx -= L * Math.round(dx / L);
      dy -= L * Math.round(dy / L);
      if (dx*dx + dy*dy < r*r) {
        totalSin += sin(p.theta);
        totalCos += cos(p.theta);
        validNeighbours++;
      }
    }
    this.nextTheta = atan2(totalSin, totalCos);
  }
}