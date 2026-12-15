// Copyright (c) 2026 - Jose A. Romero (jromero132)
// Compatible with C++17

/*
 * Advent of Code 2026 - Day 2, Task 2.
 *
 * URL: https://adventofcode.com/2026/day/2
 * Author: Jose A. Romero
 */

#include <bits/stdc++.h>

#define ll long long
#define endl '\n'

using namespace std;

int main() {
    ios_base::sync_with_stdio(false), cin.tie(nullptr);

    string pattern = "rvbgyo";
    const int pattern_size = static_cast<int>(pattern.size());

    string program;
    getline(cin, program);

    map<char, int> count;
    for (char c : pattern) {
        count[c] = 0;
    }
    for (char c : program) {
        count[c] += 1;
    }
    int ans = 0;
    for (int i = 0, j; i < pattern_size;) {
        ans += pattern_size * (count[pattern[i]] - (i > 0 ? 1 : 0));
        for (j = i + 1; j < pattern_size; ++j) {
            if (count[pattern[j]] > 0) {
                ans += pattern_size - (j - i);
                break;
            }
        }
        i = j;
    }

    cout << ans << endl;
    return 0;
}
