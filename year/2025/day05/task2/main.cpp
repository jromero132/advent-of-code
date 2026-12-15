// Copyright (c) 2025 - Jose A. Romero (jromero132)
// Compatible with C++17

/*
 * Advent of Code 2025 - Day 5, Task 2
 *
 * URL: https://adventofcode.com/2025/day/5
 * Author: Jose A. Romero
 */

#include <bits/stdc++.h>
#include <cassert>

#define ll long long
#define endl '\n'

using namespace std;

int main() {
    ios_base::sync_with_stdio(false), cin.tie(nullptr);

    vector<pair<ll, ll>> inp_ranges;
    vector<ll> ids;

    bool read_ranges = true;
    for (string line; getline(cin, line);) {
        if (line.empty()) {
            read_ranges = false;
            continue;
        }
        if (read_ranges) {
            const auto dash = line.find('-');
            assert(dash != string::npos);
            ll left = stoll(line.substr(0, dash));
            ll right = stoll(line.substr(dash + 1));
            inp_ranges.emplace_back(left, right);
        } else {
            ids.push_back(stoll(line));
        }
    }

    sort(inp_ranges.begin(), inp_ranges.end());
    vector<pair<ll, ll>> ranges = {inp_ranges[0]};
    for (int i = 1; i < inp_ranges.size(); ++i) {
        if (inp_ranges[i].first <= ranges.back().second) {
            ranges.back().second = max(ranges.back().second, inp_ranges[i].second);
        } else {
            ranges.push_back(inp_ranges[i]);
        }
    }

    sort(ids.begin(), ids.end());

    ll ans = 0;
    for (auto range : ranges) {
        ans += range.second - range.first + 1;
    }
    cout << ans << endl;
    return 0;
}
