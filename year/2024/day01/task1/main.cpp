// Copyright (c) 2024 - Jose A. Romero (jromero132)
// Compatible with C++17

/*
 * Advent of Code 2024 - Day 1, Task 1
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
    sort(group1.begin(), group1.end());
    sort(group2.begin(), group2.end());
    int ans = 0;
    for (int i = 0; i < group1.size(); ++i) {
        ans += abs(group1[i] - group2[i]);
    }
    cout << ans << endl;
    return 0;
}
