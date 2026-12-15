// Copyright (c) 2024 - Jose A. Romero (jromero132)
// Compatible with C++17

/*
 * Advent of Code 2024 - Day 1, Task 2
 *
 * URL: https://adventofcode.com/2024/day/1
 * Author: Jose A. Romero
 */

#include <bits/stdc++.h>

#define endl '\n'

using namespace std;

int main() {
    ios_base::sync_with_stdio(false), cin.tie(nullptr);
    int a;
    int b;
    vector<int> group1;
    vector<int> group2;
    while (cin >> a >> b) {
        group1.push_back(a);
        group2.push_back(b);
    }
    long long ans = 0;
    for (int x : group1) {
        ans += static_cast<long long>(x) * count(group2.begin(), group2.end(), x);
    }
    cout << ans << endl;
    return 0;
}
