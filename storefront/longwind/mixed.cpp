// Cross-instance checks. Mutually exclusive variants of one placement are never compared.
#define CONTACT_LIB
#include "support.cpp"
#include <cassert>
struct Hits {
 Surface &a,&b;
 Audit scan;
 bool touching=false;
 Hits(Surface &x, Surface &y): a(x),b(y),scan(x,y){}
 void visit(int u,int v){
  const Node &p=a.nodes[u],&q=b.nodes[v];
  if(!p.b.touches(q.b))return;
  if(!p.k&&(q.k||(p.b.hi-p.b.lo).sq()>=(q.b.hi-q.b.lo).sq())){
   visit(p.l,v);visit(p.r,v);return;
  }
  if(!q.k){visit(u,q.l);visit(u,q.r);return;}
  for(int i=p.a;i<p.a+p.k;i++)for(int j=q.a;j<q.a+q.k;j++){
   int f=a.order[i],g=b.order[j];
   if(!a.planes[f].bb.touches(b.planes[g].bb))continue;
   if(!touching && together(a.geo[f],b.geo[g]))touching=true;
   Pair h;
   if(scan.intersect(f,g,h))scan.count[2*h.kind+(h.along?0:1)]++;
  }
 }
 bool matched()const{return touching||accumulate(scan.count,scan.count+6,0LL);}
 void emit(ostream &o){
  o<<','<<touching;
  for(auto n:scan.count)o<<','<<n;
  o<<'\n';
 }
};
struct Rotor {
 int id=0,frames=0;
 vector<Tri> vertices;
 vector<array<double,12>> matrix;
 Box envelope;
 void pose(int sample, Surface &s){
  const auto &m=matrix[sample];
  s.geo=vertices;
  for(auto&t:s.geo)for(int k=0;k<3;k++){
   V v=t.p(k);
   for(int r=0;r<3;r++)t.v[3*k+r]=m[4*r]*v.x+m[4*r+1]*v.y+m[4*r+2]*v.z+m[4*r+3];
  }
  s.prepare();
  if(s.zero||s.nodes.empty())throw runtime_error("Unexpected degeneracy in moving GLB geometry");
 }
};
int main(int argc,char**argv){
 if(argc!=2)return 1;
 string folder=argv[1];int n,m;
 while(cin>>n>>m){
  int d=3*n;
  vector<Surface> assets(d);
  ofstream out(folder+"/pairs.csv");
  for(int i=0;i<d;++i){
   assets[i].read(folder+"/"+to_string(i)+".flat");
   assets[i].prepare();
   if(assets[i].zero||assets[i].nodes.empty())throw runtime_error("Invalid rest GLB");
  }
  for(int a=0;a<d;a++)for(int b=a+1;b<d;b++){
   if(a/3==b/3)continue;
   Hits h(assets[a],assets[b]);h.visit(0,0);
   out<<"rest,"<<a<<','<<b<<",-1";h.emit(out);
  }
  vector<Rotor> work(m);
  for(auto &r:work){
   cin>>r.id>>r.frames;
   Surface temp;temp.read(folder+"/r"+to_string(r.id)+".flat");r.vertices.swap(temp.geo);
   if(r.frames!=193)throw runtime_error("Invalid motion length");
   r.matrix.resize(r.frames);
   for(auto &frame:r.matrix)for(auto &v:frame)if(!(cin>>v)||!isfinite(v))throw runtime_error("Invalid motion matrix");
   for(int f=0;f<r.frames;++f){
    Surface moving;r.pose(f,moving);
    r.envelope.add(moving.nodes[0].b);
    for(int j=0;j<d;++j)if(j/3!=r.id/3){
     Hits h(moving,assets[j]);h.visit(0,0);
     if(h.matched()){
      out<<"move,"<<r.id<<','<<j<<','<<f;h.emit(out);
     }
    }
   }
  }
  // The envelopes bound all sampled rotations independently. Disjoint boxes prove
  // separation even if the other clip starts at a different sampled phase.
  for(auto &a:work)for(auto &b:work)if(a.id/3<b.id/3){
   out<<"arcs,"<<a.id<<','<<b.id<<",-1,"<<a.envelope.touches(b.envelope)<<"\n";
  }
  out.close();
 }
}
