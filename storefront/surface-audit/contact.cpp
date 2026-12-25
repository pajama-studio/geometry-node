#define AUDIT_NO_MAIN
#include "find.cpp"
#include <map>
#include <memory>
#include <sstream>
// Local city coordinates remove the island centre before the affine transform.
void world(Surface& A,double size,double turn,double ys,V o){
 double c=cos(turn),s=sin(turn);
 for(auto&t:A.geo){
  for(int j=0;j<9;j+=3){
   double x=t.v[j],z=t.v[j+2];
   t.v[j]=o.x+size*(c*x+s*z);t.v[j+1]=o.y+size*ys*t.v[j+1];t.v[j+2]=o.z+size*(c*z-s*x);
  }
 }
}
int main(int argc,char**argv){
 if(argc!=3)return 1;
 string fileA,fileB,keyA,row;int job,serial=0;
 double scaleA,turnA,scaleB,turnB,height;V pos;
 ofstream stats(string(argv[2])+".stats");
 ofstream details(string(argv[2])+".pairs");
 details<<setprecision(11);
 Surface A;
 map<string,vector<Tri>> cache;
 while(cin>>job>>keyA>>fileA>>scaleA>>turnA>>fileB>>scaleB>>turnB>>height>>pos.x>>pos.y>>pos.z){
  static string previous;
  if(previous!=keyA){
   previous=keyA;A=Surface();
   A.read(string(argv[1])+"/"+fileA+".flat");world(A,scaleA,turnA,1.,{});A.prepare();
  }
  Surface B;
  auto it=cache.find(fileB);
  if(it==cache.end()){
   B.read(string(argv[1])+"/"+fileB+".flat");cache[fileB]=B.geo;
  }else B.geo=it->second;
  if(A.nodes.empty())continue;
  world(B,scaleB,turnB,height,pos);
  // Keep the original face ID for contact reporting.
  const Box& shell=A.nodes.front().b;
  size_t n=0;
  for(int id=0;id<(int)B.geo.size();id++){
   auto&t=B.geo[id];
   bool reject=false;
   for(int axis=0;axis<3;axis++){
    if(min({t.v[axis],t.v[axis+3],t.v[axis+6]})>shell.hi[axis]+closeTol||max({t.v[axis],t.v[axis+3],t.v[axis+6]})<shell.lo[axis]-closeTol){reject=true;break;}
   }
   if(!reject){t.object=id;B.geo[n++]=t;}
  }
  B.geo.resize(n);
  Audit qc(A,B);qc.scanRays=false;
  if(n){
   B.prepare();
   if(!B.nodes.empty()){
    // A single detailed stream, indexed by offsets in the stats file.
    qc.report.swap(details);qc.run(0,0,false);qc.report.swap(details);
   }
  }
  stats<<job<<','<<details.tellp()<<',';qc.finish(stats);
  if(++serial%1000==0){cout<<serial<<endl;stats.flush();details.flush();}
 }
}
