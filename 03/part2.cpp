#include <fstream>
#include <iostream>
#include <string>
#include <cstdint>
#include <unistd.h>
#include <vector>

struct Point {
    int x;
    int y;
};

const uint8_t GRID_SIZE = 141;

int main()
{
    std::ifstream input("C:\\Users\\cmayer\\OneDrive - PROMATIS software GmbH\\Dokumente\\Advent of Code 2026\\03\\input.txt");
    if (!input)
    {
        std::cerr << "Could not open the input file!\n";
        return 1;
    }

    std::string line;

    uint8_t grid[GRID_SIZE][GRID_SIZE];
    int next[GRID_SIZE + 1][GRID_SIZE + 1];
    std::vector<Point> points;
    uint8_t grid_side_length = 0;

    // Read the file and convert into 2D array of 1s and 0s representing '#' and '.' respectively
    while (std::getline(input, line))
    {
        uint8_t y = 0;
        for (char cell : line)
        {
            if (cell == '#') {
                points.push_back({grid_side_length, y});
                grid[grid_side_length][y] = 1;
            } else {
                grid[grid_side_length][y] = 0;
            }
            next[grid_side_length][y] = points.size();
            ++y;
        }
        ++grid_side_length;
    }
    
    next[grid_side_length][0] = points.size(); // Initialize the bottom-right corner of the next array
    for (uint8_t i = 0; i < grid_side_length; ++i) {
        next[i][grid_side_length] = next[i + 1][0];
    }
    int squares_found = 0;

    // std::cout << "DEBUG - next: " << "\n";
    // for (int i = 0; i < grid_side_length + 1; ++i) {
    //     for (int j = 0; j < grid_side_length + 1; ++j) {
    //         std::cout << (int)next[i][j] << " ";
    //     }
    //     std::cout << "\n";
    // }

    // Idea: Iterate "pairs of points" and check if they form the edge of a square
    // Only test for possible "top edge of a square edge", so x1 <= x2 and y1 < y2
    for (int i = 0; i < points.size(); ++i) {
        Point p1 = points[i];
        // Only scan points to the right of p1 (p1.y < p2.y)
        for (int j = i + 1; j < points.size(); ++j) {
            Point p2 = points[j];
            if (p1.y < p2.y) {
                // Check if the other two corners of the square exist
                uint8_t dx = p2.x - p1.x;
                uint8_t dy = p2.y - p1.y;
                Point p3 = {p2.x - dy, p2.y + dx};
                Point p4 = {p1.x - dy, p1.y + dx};
                // Skip out of bounds points (p3 is always right of p4; p4 is always above or equal to p3)
                if (p4.x < 0) continue;
                if (p3.y >= GRID_SIZE) continue;
                
                squares_found += grid[p3.x][p3.y] && grid[p4.x][p4.y];
            } else {
                // Skip points that are to the left of p1
                j = next[p2.x][p1.y] - 1;
            }
        }
    }
    std::cout << squares_found << "\n";
    std::cout.flush();
    _exit(0);
}
