#include <fstream>
#include <iostream>
#include <cstdint>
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

    std::vector<uint8_t> grid;
    std::string line;
    int grid_side_length = 0;

    // Read the file and convert into 2D array of 1s and 0s representing '#' and '.' respectively
    while (std::getline(input, line))
    {
        for (char cell : line)
        {
            grid.push_back(cell == '#' ? 1 : 0);
        }
        ++grid_side_length;
    }

    int squares_found = 0;
    for (int stepsize = 1; stepsize < grid_side_length; ++stepsize) {
        for (int x = 0; x + stepsize < grid_side_length; ++x) {
            for (int y = 0; y + stepsize < grid_side_length; ++y) {
                // Utilize lazy evaluation to skip checking remaining corners if one is 0
                int conv = grid[x * grid_side_length + y] && grid[(x + stepsize) * grid_side_length + y] && grid[x * grid_side_length + (y + stepsize)] && grid[(x + stepsize) * grid_side_length + (y + stepsize)];
                if (conv == 1)
                    ++squares_found;
            }
        }
    }
    std::cout << squares_found << "\n";
    return 0;
}
