// Intersections between different addressable solids. The SAT uses all
// triangle normals, edge crosses and in-plane perpendiculars for coplanar faces.
#define AUDIT_NO_MAIN
#include "find.cpp"
#include <set>
#include <map>
const double reach=0.00002;
static bool together(const Tri &a,const Tri &b) {
 V A[3]={a.p(0),a.p(1),a.p(2)},B[3]={b.p(0),b.p(1),b.p(2)};
 auto apart=[&](V dir){
  if(dir.sq()<1.e-26)return false;
  double x0=A[0].dot(dir),x1=A[1].dot(dir),x2=A[2].dot(dir);
  double y0=B[0].dot(dir),y1=B[1].dot(dir),y2=B[2].dot(dir);
  double gap=reach*dir.len();
  return max(max(x0,x1),x2)+gap<min(min(y0,y1),y2) ||
         max(max(y0,y1),y2)+gap<min(min(x0,x1),x2);
 };
 V as[3]={A[1]-A[0],A[2]-A[1],A[0]-A[2]},bs[3]={B[1]-B[0],B[2]-B[1],B[0]-B[2]};
 V na=as[0].cross(as[1]),nb=bs[0].cross(bs[1]);
 if(apart(na)||apart(nb))return false;
 for(auto u:as) {
  if(apart(na.cross(u)))return false;
  for(auto v:bs) if(apart(u.cross(v)))return false;
 }
 for(auto v:bs) if(apart(nb.cross(v)))return false;
 return true;
}
struct Join {
 Surface&s;vector<int> root;vector<Box> boxes;set<pair<int,int>> pairs;bool every;
 Join(Surface&q,bool full):s(q),every(full){
  int n=0;
  for(const auto&t:s.geo)n=max(n,int(t.object+1));
  boxes.resize(n);root.resize(n);iota(root.begin(),root.end(),0);
  for(int i=0;i<(int)s.geo.size();i++) boxes[s.geo[i].object].add(s.planes[i].bb);
 }
 int find(int i){return i==root[i]?i:(root[i]=find(root[i]));}
 void visit(int u,int v){
  const Node&a=s.nodes[u],&b=s.nodes[v];
  if(!a.b.touches(b.b))return;
  if(!a.k && u==v){visit(a.l,a.l);visit(a.r,a.r);visit(a.l,a.r);return;}
  if(!a.k){visit(a.l,v);visit(a.r,v);return;}
  if(!b.k){visit(u,b.l);visit(u,b.r);return;}
  for(int i=a.a;i<a.a+a.k;i++)for(int j=u==v?i+1:b.a;j<b.a+b.k;j++){
   int p=s.order[i],q=s.order[j];
   int f=s.geo[p].object,g=s.geo[q].object;
   if(f==g)continue;
   if(!every && find(f)==find(g))continue;
   if(!s.planes[p].bb.touches(s.planes[q].bb))continue;
   auto key=minmax(f,g);
   if(every&&pairs.count(key))continue;
   if(!together(s.geo[p],s.geo[q]))continue;
   if(every)pairs.insert(key);
   root[find(f)]=find(g);
  }
 }
};
#ifndef CONTACT_LIB
int main(int argc,char**argv){
 string name;
 while(cin>>name){
  Surface s;s.read(string(argv[1])+"/"+name+".flat");s.prepare();
  Join graph(s,argc>2);graph.visit(0,0);
  ofstream report(string(argv[1])+"/"+name+".link");
  report<<setprecision(9);
  if(graph.every){for(auto[a,b]:graph.pairs)report<<a<<','<<b<<'\n';}
  else for(int i=0;i<(int)graph.root.size();i++)report<<i<<','<<graph.find(i)<<','<<graph.boxes[i].lo<<','<<graph.boxes[i].hi<<'\n';
 }
}

#endif
