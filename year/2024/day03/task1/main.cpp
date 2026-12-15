// Copyright (c) 2024 - Jose A. Romero (jromero132)
// Compatible with C++17

/*
 * Advent of Code 2024 - Day 3, Task 1
 *
 * URL: https://adventofcode.com/2024/day/3
 * Author: Jose A. Romero
 */

#include <bits/stdc++.h>

#define endl '\n'

using namespace std;

int main() try {
    ios_base::sync_with_stdio(false), cin.tie(nullptr);
    regex multiplication(R"(mul\((\d{1,3}),(\d{1,3})\))");
    int ans = 0;
    string line;
    while (getline(cin, line)) {
        smatch m;
        auto start = line.cbegin();
        while (regex_search(start, line.cend(), m, multiplication)) {
            ans += stoi(m[1].str()) * stoi(m[2].str());
            start = m.suffix().first;
        }
    }
    cout << ans << endl;
    return 0;
} catch (const exception& error) {
    cerr << error.what() << endl;
    return 1;
}
