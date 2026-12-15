// Copyright (c) 2025 - Jose A. Romero (jromero132)
// Compatible with C++17

/*
 * Advent of Code 2025 - Day 1, Task 2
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
        int num = stoi(line.substr(1));

        if (line[0] == 'L') {
            ans += abs(dial - num) / 100;
            if (dial != 0 && dial <= num) {
                ++ans;
            }
            dial = (((dial - num) % 100) + 100) % 100;  // Ensure the final number is positive
        } else {
            ans += (dial + num) / 100;
            dial = (dial + num + 100) % 100;
        }
    }
    cout << ans << endl;
    return 0;
}
