#include <fstream>
#include <iostream>
#include <string>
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

    std::vector<uint8_t> grid;
    grid.reserve(GRID_SIZE * GRID_SIZE);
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
                grid.push_back(1);
            } else {
                grid.push_back(0);
            }
            ++y;
        }
        ++grid_side_length;
    }

    int squares_found = 0;

    // Idea: Iterate "pairs of points" and check if they form the edge of a square
    // Only test for possible "top edge of a square", so x1 < x2 and y1 < y2
    for (int i = 0; i < points.size(); ++i) {
        Point p1 = points[i];
        for (int j = i + 1; j < points.size(); ++j) {
            Point p2 = points[j];
            if (p1.x < p2.x && p1.y <= p2.y) {
                // Check if the other two corners of the square exist
                uint8_t dx = p2.x - p1.x;
                uint8_t dy = p2.y - p1.y;
                Point p3 = {p2.x - dy, p2.y + dx};
                Point p4 = {p1.x - dy, p1.y + dx};
                // Skip out of bounds points
                if (p3.x < 0 || p3.y < 0 || p4.x < 0 || p4.y < 0) continue;
                if (p3.x >= grid_side_length || p3.y >= grid_side_length || p4.x >= grid_side_length || p4.y >= grid_side_length) continue;
                
                squares_found += grid[p3.x * grid_side_length + p3.y] && grid[p4.x * grid_side_length + p4.y];
            }
        }
    }
    std::cout << squares_found << "\n";
    std::cout.flush();
    _exit(0);
}
