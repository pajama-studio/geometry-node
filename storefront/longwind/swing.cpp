// Sweep each animated fixture against the entire placed display at source frame rate.
#define CONTACT_LIB
#include "support.cpp"
struct Crossings {
 const Surface &still,&moving;
 set<pair<int,int>> pairs;
 bool solids;
 Crossings(const Surface&a,const Surface&b,bool s):still(a),moving(b),solids(s){}
 void visit(int u,int v){
  const Node&a=still.nodes[u],&b=moving.nodes[v];
  if(!a.b.touches(b.b))return;
  if(!a.k){visit(a.l,v);visit(a.r,v);return;}
  if(!b.k){visit(u,b.l);visit(u,b.r);return;}
  for(int i=a.a;i<a.a+a.k;i++)for(int j=b.a;j<b.a+b.k;j++){
   int p=still.order[i],q=moving.order[j];
   auto key=make_pair(still.geo[p].object,moving.geo[q].object);
   if(pairs.count(key)||!still.planes[p].bb.touches(moving.planes[q].bb))continue;
   if(together(still.geo[p],moving.geo[q]))pairs.insert(key);
  }
 }
};
int main(int argc,char**argv){
 string id,job;V centre,axis;int frames;
 while(cin>>id>>job>>centre.x>>centre.y>>centre.z>>axis.x>>axis.y>>axis.z>>frames){
  Surface a,start;
  a.read(string(argv[1])+"/"+id+".flat");a.prepare();
  start.read(string(argv[1])+"/"+job+".flat");
  ofstream out(string(argv[1])+"/"+job+".csv");
  for(int f=0;f<frames;f++){
   double theta;cin>>theta;double c=cos(theta),s=sin(theta);
   Surface b;b.geo=start.geo;
   for(auto&t:b.geo)for(int k=0;k<3;k++){
    auto v=t.p(k)-centre;
    auto p=centre+v*c+axis.cross(v)*s+axis*((1.-c)*axis.dot(v));
    for(int i=0;i<3;i++)t.v[k*3+i]=p[i];
   }
   b.prepare();if(b.zero)throw runtime_error(job+" collapsed");
   Crossings hits(a,b,true);
   hits.visit(0,0);
   out<<f;
   for(auto [p,q]:hits.pairs)out<<","<<p<<"/"<<q;
   out<<"\n";
  }
 }
}
