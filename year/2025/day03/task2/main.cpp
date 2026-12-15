// Copyright (c) 2025 - Jose A. Romero (jromero132)
// Compatible with C++17

/*
 * Advent of Code 2025 - Day 3, Task 2
 *
 * URL: https://adventofcode.com/2025/day/3
 * Author: Jose A. Romero
 */

#include <bits/stdc++.h>

#define ll long long
#define endl '\n'

using namespace std;

int main() {
    ios_base::sync_with_stdio(false), cin.tie(nullptr);

    const int n_turns = 12;
    ll ans = 0;
    string line;
    while (getline(cin, line)) {
        vector<string::iterator> digits;
        auto it = line.begin();
        for (int i = n_turns - 1; i >= 0; --i) {
            digits.push_back(max_element(it, line.end() - i));
            it = digits.back() + 1;
        }
        string num;
        for (auto iter : digits) {
            num += *iter;
        }
        ans += stoll(num);
    }
    cout << ans << endl;
    return 0;
}
