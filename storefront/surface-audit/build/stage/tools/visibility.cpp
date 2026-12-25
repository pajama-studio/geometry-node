// Cosine-weighted sky visibility in object space. Each of the Fibonacci
// directions rasterizes the whole object once. No lights or camera get baked.
#include <algorithm>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>
using namespace std;
struct V {
    float x, y, z;
    float dot(V b) const { return x * b.x + y * b.y + z * b.z; }
    V operator-(V b) const { return {x - b.x, y - b.y, z - b.z}; }
};
template <class T> vector<T> readArray(size_t n) {
    vector<T> a(n);
    if (fread(a.data(), sizeof(T), n, stdin) != n)
        exit(1);
    return a;
}
int main() {
    auto sizes = readArray<unsigned>(2);
    int n = sizes[0];
    auto p = readArray<V>(n), normal = readArray<V>(n);
    auto idx = readArray<unsigned>(sizes[1]);
    int side = n > 24000 ? 576 : n > 3000 ? 320 : 160;
    vector<V> q(n);
    vector<float> depth(side * side), blocked(n), weights(n);
    int count = 48;
    for (int k = 0; k < count; k++) {
        float y = 1.f - (k + .5f) * 2 / count, r = sqrtf(1 - y * y), a = k * 2.39996323f,
              c = cosf(a), s = sinf(a);
        V d = {r * c, y, r * s}, u = {s, 0, -c}, v = {-c * y, r, -s * y};
        float x0 = 1e6, y0 = 1e6, x1 = -1e6, y1 = -1e6;
        for (int i = 0; i < n; i++) {
            V b = {p[i].dot(u), p[i].dot(v), p[i].dot(d)};
            q[i] = b;
            x0 = min(x0, b.x);
            x1 = max(x1, b.x);
            y0 = min(y0, b.y);
            y1 = max(y1, b.y);
        }
        float scale = (side - 3) / max({x1 - x0, y1 - y0, .01f});
        for (auto &b : q) {
            b.x = (b.x - x0) * scale + 1;
            b.y = (b.y - y0) * scale + 1;
        }
        fill(depth.begin(), depth.end(), -1e6f);
        for (size_t j = 0; j < idx.size(); j += 3) {
            V A = q[idx[j]], B = q[idx[j + 1]], C = q[idx[j + 2]], ab = B - A, ac = C - A;
            float det = ab.x * ac.y - ac.x * ab.y;
            if (abs(det) < .02f)
                continue;
            int left = ceilf(min({A.x, B.x, C.x})), right = max({A.x, B.x, C.x});
            int top = ceilf(min({A.y, B.y, C.y})), bottom = max({A.y, B.y, C.y});
            float id = 1.f / det;
            for (int py = top; py <= bottom; py++)
                for (int px = left; px <= right; px++) {
                    float w = ((px - A.x) * ac.y - (py - A.y) * ac.x) * id;
                    float t = ((py - A.y) * ab.x - (px - A.x) * ab.y) * id;
                    if (w < 0 || t < 0 || w + t > 1)
                        continue;
                    float &z = depth[py * side + px];
                    z = max(z, A.z + w * ab.z + t * ac.z);
                }
        }
        for (int i = 0; i < n; i++) {
            float dot = normal[i].dot(d);
            if (dot < .02f)
                continue;
            float w = dot * (1 + .24f * y);
            weights[i] += w;
            auto b = q[i];
            float dz = depth[int(b.y + .5f) * side + int(b.x + .5f)] - b.z;
            if (dz * scale * dot > .77f)
                blocked[i] += w;
        }
    }
    for (int i = 0; i < n; i++)
        putchar(lroundf(255.f * (1 - blocked[i] / max(.01f, weights[i]))));
}
