// Copyright (c) 2026 - Jose A. Romero (jromero132)
// Compatible with C++17

/*
 * Advent of Code 2026 - Day 2, Task 1.
 *
 * URL: https://adventofcode.com/2026/day/2
 * Author: Jose A. Romero
 */

#include <bits/stdc++.h>
#include <cassert>
#include <iostream>
#include <map>
#include <string>

#define ll long long
#define endl '\n'

using namespace std;

int main() {
    ios_base::sync_with_stdio(false), cin.tie(nullptr);

    map<char, int> pattern = {{'r', 0}, {'o', 1}, {'y', 2}, {'g', 3}, {'b', 4}, {'v', 5}};
    const int pattern_size = static_cast<int>(pattern.size());

    string program;
    getline(cin, program);

    int ans = 0;
    int idx = 0;
    for (char c : program) {
        int next_idx = pattern[c];
        ans += next_idx == idx ? pattern_size : (next_idx - idx + pattern_size) % pattern_size;
        idx = next_idx;
    }
    cout << ans << endl;
    return 0;
}
