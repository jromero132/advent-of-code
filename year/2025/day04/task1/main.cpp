// Copyright (c) 2025 - Jose A. Romero (jromero132)
// Compatible with C++17

/*
 * Advent of Code 2025 - Day 4, Task 1
 *
 * URL: https://adventofcode.com/2025/day/4
 * Author: Jose A. Romero
 */

#include <bits/stdc++.h>

#define endl '\n'

using namespace std;

int main() {
    ios_base::sync_with_stdio(0), cin.tie(0), cout.tie(0);

    vector<vector<char>> grid;
    string line;
    while (getline(cin, line)) {
        grid.push_back({});
        for (auto c : line) {
            grid.back().push_back(c);
        }
    }

    int n = grid.size(), m = grid[0].size();
    int ans = 0;

    for (int i = 0 ; i < n ; ++i) {
        for (int j = 0 ; j < m ; ++j) {
            if (grid[i][j] == '@') {
                int cnt = 0;
                for (int di = -1 ; di <= 1 ; ++di) {
                    for (int dj = -1 ; dj <= 1 ; ++dj) {
                        cnt += 0 <= i + di && i + di < n && 0 <= j + dj && j + dj < m && grid[i + di][j + dj] == '@';
                    }
                }
                // It should be less than 5 because when di = dj = 0 then it counts itself :)
                ans += cnt < 5;
            }
        }
    }
    cout << ans << endl;
    return 0;
}
