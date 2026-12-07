#include <iostream>
#include <chrono>

using namespace std;

long long fib_fly(int n) {
    if (n == 0)
        return 0;

    if (n == 1)
        return 1;

    long long pprev = 0;
    long long prev = 1;
    long long cur;

    for (int i = 2; i <= n; i++) {
        cur = pprev + prev;
        pprev = prev;
        prev = cur;
    }

    return cur;
}

int main() {
    for (int n = 1; n < 1000000; n += 10000) {

        auto st = chrono::high_resolution_clock::now();

        fib_fly(n);

        auto end = chrono::high_resolution_clock::now();

        chrono::duration<double> elapsed = end - st;

        double t = elapsed.count();

        cout << n << " " << t / n << endl;
    }

    return 0;
}