// Copyright (c) 2026 - Jose A. Romero (jromero132)
// Compatible with C++17

/*
 * Advent of Code 2026 - Day 1, Task 1.
 *
 * URL: https://adventofcode.com/2026/day/1
 * Author: Jose A. Romero
 */

#include <bits/stdc++.h>

#define ll long long
#define endl '\n'

using namespace std;

int main() {
    ios_base::sync_with_stdio(false), cin.tie(nullptr);

    map<int, int> freq;
    for (int num; cin >> num;) {
        freq[num]++;
    }

    // Convert the frequency map to a vector of pairs for sorting
    vector<pair<int, int>> freq_vec(freq.begin(), freq.end());

    // Sort the vector by frequency in descending order
    sort(freq_vec.begin(), freq_vec.end(), [](const pair<int, int>& a, const pair<int, int>& b) {
        return b.second < a.second;  // sort by frequency descending
    });

    // Calculate the product of the three most frequent numbers
    ll ans = 1;
    for (int i = 0; i < 3 && i < freq_vec.size(); ++i) {
        ans *= freq_vec[i].first;
    }
    cout << ans << endl;
    return 0;
}
