// Read addressable solids and test non-adjacent faces as well as structural connections.
#define CONTACT_LIB
#include "support.cpp"
struct Graph {
 Surface &s;
 set<pair<int,int>> pairs;
 vector<pair<int,int>> selfHits;
 bool sameVertex(const Tri &x,const Tri &y){
  for(int a=0;a<3;++a)for(int b=0;b<3;++b)
   if((x.p(a)-y.p(b)).sq()<1e-18)return true;
  return false;
 }
 void run(int i,int j){
  const auto &a=s.nodes[i],&b=s.nodes[j];
  if(!a.b.touches(b.b))return;
  if(i==j&&!a.k){run(a.l,a.l);run(a.l,a.r);run(a.r,a.r);return;}
  if(!a.k){run(a.l,j);run(a.r,j);return;}
  if(!b.k){run(i,b.l);run(i,b.r);return;}
  for(int u=a.a;u<a.a+a.k;u++)for(int v=(i==j?u+1:b.a);v<b.a+b.k;v++){
   int f=s.order[u],g=s.order[v];
   int x=s.geo[f].object,y=s.geo[g].object;
   if(!s.planes[f].bb.touches(s.planes[g].bb))continue;
   if(x==y){
    if(!sameVertex(s.geo[f],s.geo[g])&&together(s.geo[f],s.geo[g]))selfHits.push_back({f,g});
   }else{
    auto key=minmax(x,y);
    if(!pairs.count(key)&&together(s.geo[f],s.geo[g]))pairs.insert(key);
   }
  }
 }
};
int main(int argc,char**argv){
 if(argc!=2)return 1;
 string name;while(cin>>name){
  string src=string(argv[1])+"/"+name;
  Surface b;b.read(src+".flat");b.prepare();
  Graph g{b};g.run(0,0);
  ofstream out(src+".join");
  for(auto [a,c]:g.pairs)out<<"link,"<<a<<","<<c<<"\n";
  for(auto [a,c]:g.selfHits)out<<"self,"<<b.geo[a].object<<","<<a<<","<<c<<"\n";
  out<<"zero,"<<b.zero<<"\n";
  out.close();cout<<name<<" "<<b.geo.size()<<" "<<g.pairs.size()<<" "<<g.selfHits.size()<<"\n";
 }
}
