// Copyright (c) 2025 - Jose A. Romero (jromero132)
// Compatible with C++17

/*
 * Advent of Code 2025 - Day 1, Task 1
 *
 * URL: https://adventofcode.com/2025/day/1
 * Author: Jose A. Romero
 */

#include <bits/stdc++.h>

#define endl '\n'

using namespace std;

int main() {
    ios_base::sync_with_stdio(false), cin.tie(nullptr);

    int ans = 0;
    int dial = 50;
    string line;
    while (getline(cin, line)) {
        dial += (line[0] == 'L' ? -1 : 1) * stoi(line.substr(1));
        dial %= 100;
        if (dial == 0) {
            ++ans;
        }
    }
    cout << ans << endl;
    return 0;
}
