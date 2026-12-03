#include <fstream>
#include <iostream>
#include <string>
#include <vector>

int main()
{
    std::ifstream input("C:\\Users\\cmayer\\OneDrive - PROMATIS software GmbH\\Dokumente\\Advent of Code 2026\\03\\input.txt");
    if (!input)
    {
        std::cerr << "Could not open the input file!\n";
        return 1;
    }

    std::vector<std::vector<int>> grid;
    std::string line;

    // Read the file and convert into 2D array of 1s and 0s representing '#' and '.' respectively
    while (std::getline(input, line))
    {
        std::vector<int> row;
        row.reserve(line.size());
        for (char cell : line)
        {
            if (cell == '#')
                row.push_back(1);
            else
                row.push_back(0);
        }
        grid.push_back(std::move(row));
    }

    int grid_side_length = grid.size();

    // std::cout << "Grid side length: " << grid_side_length << ", " << grid[0].size() << "\n";

    int squares_found = 0;
    for (int stepsize = 1; stepsize < grid_side_length; ++stepsize) {
        int gap = grid_side_length - stepsize - 1;
        std::vector<int> results;
        results.resize((gap + 1) * (gap + 1) * (stepsize + 1), 0);
        for (int x = 0; x + stepsize < grid_side_length; ++x) {
            for (int y = 0; y + stepsize < grid_side_length; ++y) {
                for (int r = 0; r < stepsize; ++r) {
                    int conv = grid[x][y + r] + grid[x + stepsize - r][y] + grid[x + r][y + stepsize] + grid[x + stepsize][y + stepsize - r];
                    results.at((x * (gap + 1) + y) * (stepsize + 1) + r) = conv;
                }
            }
        }
        for (int result : results) {
            if (result == 4) {
                ++squares_found;
            }
        }
    }
    std::cout << squares_found << "\n";
    return 0;
}
