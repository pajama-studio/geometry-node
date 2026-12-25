// Signed coplanar clipping, per-mesh and transformed placement tests.
// One raw record is nine little-endian floats and a uint32 object ID.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstddef>
#include <cstdint>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <numeric>
#include <string>
#include <utility>
#include <vector>
using namespace std;
struct V{
 double x=0,y=0,z=0;
 double operator[](int i)const{return i==0?x:i==1?y:z;}
 V operator+(V b)const{return {x+b.x,y+b.y,z+b.z};}
 V operator-(V b)const{return {x-b.x,y-b.y,z-b.z};}
 V operator*(double u)const{return {x*u,y*u,z*u};}
 double dot(V b)const{return x*b.x+y*b.y+z*b.z;}
 V cross(V b)const{return {y*b.z-z*b.y,z*b.x-x*b.z,x*b.y-y*b.x};}
 double sq()const{return dot(*this);}
 double len()const{return sqrt(sq());}
 V norm()const{return (*this)*(1./len());}
};
const double tol=2e-6,closeTol=2e-4,angular=1.-5.e-7;
struct Tri {float v[9];uint32_t object;V p(int i)const{return {v[i*3],v[3*i+1],v[3*i+2]};}};
static_assert(sizeof(Tri)==40);
struct Box {
 V lo={1e35,1e35,1e35},hi={-1e35,-1e35,-1e35};
 void add(V p){
  lo={min(lo.x,p.x),min(lo.y,p.y),min(lo.z,p.z)};
  hi={max(hi.x,p.x),max(hi.y,p.y),max(hi.z,p.z)};
 }
 void add(const Box& b){add(b.lo);add(b.hi);}
 bool touches(const Box&b) const{
  return hi.x+closeTol>=b.lo.x && hi.y+closeTol>=b.lo.y && hi.z+closeTol>=b.lo.z && lo.x<=b.hi.x+closeTol && lo.y<=b.hi.y+closeTol && lo.z<=b.hi.z+closeTol;
 }
 bool ray(V p,V inv)const{
  double t0=0,t1=1.e35;
  for(int i=0;i<3;i++){
   double l=(lo[i]-p[i])*inv[i],u=(hi[i]-p[i])*inv[i];
   t0=max(t0,min(l,u)); t1=min(t1,max(l,u));
  }
  return t1>=t0;
 }
};
struct Plane {V n;double area;Box bb;};
struct Node{Box b;int a=0,k=0,l=-1,r=-1;};
struct Pair {
 int kind; // 0 exact, 1 partial, 2 close
 bool along,visible;
 int i,j;double area,gap;V center,normal,ray;
};
ostream& operator<<(ostream& out,V a){return out<<a.x<<','<<a.y<<','<<a.z;}
struct Surface {
 vector<Tri> geo;vector<Plane> planes;vector<Node> nodes;vector<int> order;
 long long zero=0;
 void read(const string&path){
  ifstream fi(path,ios::binary|ios::ate);
  if(!fi)throw runtime_error("no flat stream at "+path);
  size_t n=fi.tellg();
  if(!n||n%40)throw runtime_error("not a set of triangles");
  geo.resize(n/40);fi.seekg(0);fi.read((char*)geo.data(),n);fi.close();
 }
 void prepare(){
  planes.resize(geo.size());order.reserve(geo.size());nodes.reserve(geo.size()/3+5);
  for(int i=0;i<(int)geo.size();i++){
   auto&t=geo[i];auto&p=planes[i];
   V a=t.p(0),b=t.p(1),c=t.p(2);
   p.bb.add(a);p.bb.add(b);p.bb.add(c);
   p.n=(b-a).cross(c-a);double n=p.n.len();p.area=.5*n;
   if(!isfinite(n))throw runtime_error("invalid position");
   if(n<2.e-13){zero++;continue;}
   p.n=p.n*(1./n);order.push_back(i);
  }
  if(!order.empty())make(0,order.size());
 }
 int make(int a,int end){
  int id=nodes.size();nodes.emplace_back();
  Box box;for(int j=a;j<end;j++)box.add(planes[order[j]].bb);
  nodes[id].b=box;
  if(end-a<=10){nodes[id].a=a;nodes[id].k=end-a;return id;}
  V span=box.hi-box.lo;int axis=span.x>=span.y?0:1;if(span.z>span[axis])axis=2;
  int mid=(a+end)/2;
  nth_element(order.begin()+a,order.begin()+mid,order.begin()+end,[&](int i,int j){
   const Box& A=planes[i].bb;const Box&B=planes[j].bb;return A.lo[axis]+A.hi[axis]<B.lo[axis]+B.hi[axis];
  });
  int left=make(a,mid),right=make(mid,end);nodes[id].l=left;nodes[id].r=right;return id;
 }
 bool rayblocked(int id,V p,V d,V inv,int i,int j)const{
  const Node& N=nodes[id];if(!N.b.ray(p,inv))return false;
  if(N.k==0)return rayblocked(N.l,p,d,inv,i,j)||rayblocked(N.r,p,d,inv,i,j);
  for(int x=N.a;x<N.a+N.k;x++){
   int m=order[x];if(m==i||m==j)continue;
   V q=geo[m].p(0),e1=geo[m].p(1)-q,e2=geo[m].p(2)-q;
   V u=d.cross(e2);double det=e1.dot(u);
   if(fabs(det)<1e-15)continue;
   double s=1./det;V r=p-q;double a=r.dot(u)*s;
   if(a<0||a>1)continue;
   V v=r.cross(e1);double b=d.dot(v)*s;
   if(b<0||a+b>1)continue;
   if(e2.dot(v)*s>1e-5)return true;
  }
  return false;
 }
 bool see(Pair& q,int i,int j)const{
  V u=q.normal.cross(fabs(q.normal.y)<.886?V{0.,1.,0.}:V{1.,0.,0.}).norm();
  V v=q.normal.cross(u);
  for(int n=0;n<9;n++){
   double a=.7853981633974483*n;
   V d=n==0?q.normal:(q.normal+(u*cos(a)+v*sin(a))*(n%2?.816:1.729)).norm();
   V from=q.center+q.normal*(tol*2.);V inv={1./(d.x+1e-26),1./(d.y+1e-26),1./(d.z+1e-26)};
   if(!rayblocked(0,from,d,inv,i,j)){q.ray=d;return true;}
  }
  return false;
 }
};
struct Audit {
 Surface &A,&B;
 int crossLayer=0;
 long long count[6]={},seen[6]={},tiny=0;
 double area[6]={},exposed[6]={};
 vector<Pair> picks;
 ofstream report;
 bool scanRays=true;
 Audit(Surface&x,Surface&y):A(x),B(y){}
 bool intersect(int i,int j,Pair&out){
  auto &a=A.geo[i],&b=B.geo[j];auto &p=A.planes[i],&q=B.planes[j];
  double cosN=p.n.dot(q.n);
  if(fabs(cosN)<angular)return false;
  V a0=a.p(0),b0=b.p(0); double dist=0.;
  for(int k=0;k<3;k++)dist=max(dist,max(fabs((b.p(k)-a0).dot(p.n)),fabs((a.p(k)-b0).dot(q.n))));
  if(dist>closeTol)return false;
  bool exact=dist<=tol;
  if(exact){
   bool matched=false;
   for(int f=0;f<3&&!matched;f++)for(int r:{1,2}){
    bool ok=true;for(int z=0;z<3;z++)if((a.p(z)-b.p((f+r*z)%3)).sq()>tol*tol){ok=false;break;}
    if(ok){matched=true;break;}
   }
   exact=matched;
  }
  V poly[12],scratch[12];int n=3;
  for(int k=0;k<3;k++)poly[k]=a.p(k);
  if(!exact)for(int k=0;k<3;k++){
   V s=b.p(k),axis=q.n.cross(b.p((k+1)%3)-s);
   int h=0;
   for(int v=0;v<n;v++){
    V x=poly[v],y=poly[(v+1)%n];
    double u=(x-s).dot(axis),w=(y-s).dot(axis);
    if(u>=0)scratch[h++]=x;
    if((u<0)!=(w<0))scratch[h++]=x+(y-x)*(u/(u-w));
   }
   if(h<3)return false;
   copy(scratch,scratch+h,poly);n=h;
  }
  double ar=0.;V mid{};
  for(int v=1;v<n-1;v++){
   double tri=fabs(p.n.dot((poly[v]-poly[0]).cross(poly[v+1]-poly[0])))*.5;
   ar+=tri;mid=mid+(poly[0]+poly[v]+poly[v+1])*(tri/3.);
  }
  if(ar<1.e-13)return false;
  if(!exact && (ar<1.e-9||ar<.0001*min(p.area,q.area))){tiny++;return false;}
  int kind=exact?0:(dist<=tol?1:2);
  out={kind,cosN>=0,false,i,j,ar,dist,mid*(1./ar),p.n,{}};
  return true;
 }
 void run(int na,int nb,bool within){
  const Node &a=A.nodes[na],&b=B.nodes[nb];
  if(!a.b.touches(b.b))return;
  if(!a.k&&!b.k&&within&&na==nb){
   run(a.l,a.l,true);run(a.l,a.r,true);run(a.r,a.r,true);return;
  }
  if(!a.k&&(b.k||(a.b.hi-a.b.lo).sq()>=(b.b.hi-b.b.lo).sq())){
   run(a.l,nb,within);run(a.r,nb,within);return;
  }
  if(!b.k){run(na,b.l,within);run(na,b.r,within);return;}
  for(int x=a.a;x<a.a+a.k;x++)for(int y=b.a;y<b.a+b.k;y++){
   if(within && na==nb && y<=x)continue;
   int i=A.order[x],j=B.order[y];if(within&&j<i)swap(i,j);
   auto &pa=A.planes[i],&pb=B.planes[j];
   if(!pa.bb.touches(pb.bb))continue;
   Pair hit;
   if(!intersect(i,j,hit))continue;
   int group=2*hit.kind+(hit.along?0:1);
   count[group]++;area[group]+=hit.area;
   if(within&&scanRays&&hit.along){
    hit.visible=A.see(hit,i,j);
    if(hit.visible){seen[group]++;exposed[group]+=hit.area;}
   }
   if(report)report<<group<<','<<i<<','<<j<<','<<A.geo[i].object<<','<<B.geo[j].object<<','<<hit.area<<','<<hit.gap<<','<<hit.center<<','<<hit.normal<<','<<hit.visible<<','<<hit.ray<<'\n';
  }
 }
 void finish(ostream&out){
  out<<A.geo.size()<<','<<A.zero<<','<<tiny;
  for(int t=0;t<6;t++)out<<','<<count[t]<<','<<area[t]<<','<<seen[t]<<','<<exposed[t];
  out<<'\n';
 }
};
#ifndef AUDIT_NO_MAIN
int main(int argc,char**argv){
 if(argc!=3)return 1;
 string name;
 while(cin>>name){
  Surface a;a.read(string(argv[1])+"/"+name+".flat");a.prepare();
  string fixed=string(argv[2])+"/"+name;
  Audit audit(a,a);
  audit.report.open(fixed+".csv");audit.report<<setprecision(10);
  if(!a.order.empty())audit.run(0,0,true);
  ofstream summary(fixed+".counts");summary<<setprecision(13);
  audit.finish(summary);audit.report.close();summary.close();
  cout<<name<<" "<<a.geo.size()<<" ";audit.finish(cout);cout.flush();
 }
}
#endif
