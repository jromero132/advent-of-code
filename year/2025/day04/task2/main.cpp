// Copyright (c) 2025 - Jose A. Romero (jromero132)
// Compatible with C++17

/*
 * Advent of Code 2025 - Day 4, Task 2
 *
 * URL: https://adventofcode.com/2025/day/4
 * Author: Jose A. Romero
 */

#include <bits/stdc++.h>

#define endl '\n'

using namespace std;

int count_rolls(const vector<vector<char>>& grid, pair<size_t, size_t> position) {
    size_t row = position.first;
    size_t column = position.second;
    size_t row_begin = row == 0 ? 0 : row - 1;
    size_t row_end = row < grid.size() - 1 ? row + 1 : row;
    size_t column_begin = column == 0 ? 0 : column - 1;
    size_t column_end = column < grid[0].size() - 1 ? column + 1 : column;
    int count = 0;
    for (size_t r = row_begin; r <= row_end; ++r) {
        for (size_t c = column_begin; c <= column_end; ++c) {
            if (grid[r][c] == '@') {
                ++count;
            }
        }
    }
    return count;
}

int main() {
    ios_base::sync_with_stdio(false), cin.tie(nullptr);

    vector<vector<char>> grid;
    string line;
    while (getline(cin, line)) {
        grid.emplace_back();
        for (auto c : line) {
            grid.back().push_back(c);
        }
    }

    size_t n = grid.size();
    size_t m = grid[0].size();
    int ans = 0;
    int cur = -1;

    // Performance does not matter for this one since the grid is 136 x 136 :)
    while (cur != 0) {
        cur = 0;
        for (size_t i = 0; i < n; ++i) {
            for (size_t j = 0; j < m; ++j) {
                if (grid[i][j] == '@') {
                    // The count includes the current roll.
                    if (count_rolls(grid, {i, j}) < 5) {
                        ++cur;
                        // We can remove it here already, since at the end of this step, it will be
                        // removed anyways
                        // and it won't be counted in next step, for the next rolls.
                        // So it really does not matter if we remove it here or in another run after
                        // the for loops :)
                        grid[i][j] = '.';
                    }
                }
            }
        }
        ans += cur;
    }
    cout << ans << endl;
    return 0;
}
