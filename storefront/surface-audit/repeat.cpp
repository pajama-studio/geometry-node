// Second implementation. Bit-identical triangles, independent of vertex IDs or winding.
// No plane tests, no acceleration tree, no positional tolerance.
#include <array>
#include <algorithm>
#include <vector>
#include <string>
#include <iostream>
#include <fstream>
#include <cstring>
#include <cstdint>
using namespace std;
using P = array<uint32_t,3>;
using Key = array<P,3>;
struct Face { Key xyz; uint32_t sign; };
int main(int argc,char**argv){
 string name;
 while(cin>>name){
  string f=string(argv[1])+"/"+name+".flat";
  ifstream fi(f,ios::binary|ios::ate);
  if(!fi)return 1;
  size_t n=fi.tellg();if(n%40)return 2;
  vector<Face>A(n/40);
  fi.seekg(0);fi.read((char*)A.data(),n);
  uint64_t degen=0;
  for(auto&r:A){
   auto&a=r.xyz;
   for(P&v:a)for(auto&x:v)if(x==0x80000000)x=0;
   r.sign=0;
   if(a[0]>a[1]){swap(a[0],a[1]);r.sign^=1;}
   if(a[1]>a[2]){swap(a[1],a[2]);r.sign^=1;}
   if(a[0]>a[1]){swap(a[0],a[1]);r.sign^=1;}
   if(a[0]==a[1]||a[1]==a[2]){r.sign=2;degen++;}
  }
  sort(A.begin(),A.end(),[](const Face&x,const Face&y){return x.xyz<y.xyz;});
  int64_t front=0,back=0;
  for(size_t x=0;x<A.size();){
   size_t end=x;int64_t p=0,m=0;
   while(end<A.size()&&A[end].xyz==A[x].xyz){
    p+=A[end].sign==0;m+=A[end].sign==1;end++;
   }
   front+=p*(p-1)/2+m*(m-1)/2;back+=p*m;x=end;
  }
  cout<<name<<","<<A.size()<<","<<front<<","<<back<<","<<degen<<"\n";
 }
}
