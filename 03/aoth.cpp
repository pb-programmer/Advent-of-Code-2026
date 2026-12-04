#include <cerrno>
#include <stdio.h>
#include <cstring>
#include <cstdint>
#include <unistd.h>
#include <algorithm>

struct Point {
    int16_t x;
    int16_t y;
};

const uint8_t MAX_GRID_SIZE = 150;
const size_t MAX_POINTS = MAX_GRID_SIZE * MAX_GRID_SIZE;
const size_t PAGE_SIZE = 4096;
static constexpr size_t READ_BUF_CAP = 1 << 16; // 64 KB
// Make it easy for the compiler to do SIMD magic (one can dream :D)
alignas(64) static char buf[READ_BUF_CAP];
alignas(64) static uint8_t grid[MAX_GRID_SIZE][MAX_GRID_SIZE];
alignas(64) static uint16_t next[MAX_GRID_SIZE + 1][MAX_GRID_SIZE + 1];
static char output[64];
alignas(64) static Point points[MAX_POINTS];

// We expect ~22kb of STDIN input -> stdio has too much overhead, use a buffered read approach
static size_t stdin_read_to_buffer(char* pBuff, size_t buf_cap) {
    size_t total = 0;
    // One read is probably sufficient, but loop to handle partial reads and EINTR just in case
    while (total < buf_cap) {
        ssize_t n = ::read(0, pBuff + total, buf_cap - total);
        if (n > 0) {
            total += static_cast<size_t>(n);
        } else if (n == 0) {
            break; // EOF
        } else if (errno != EINTR) {
            break;
        }
    }
    return total;
}

static uint8_t find_first_lf(const char* pBuff, size_t len) {
    const void* lf_ptr = std::memchr(pBuff, '\n', len);
    const char* lf = lf_ptr ? static_cast<const char*>(lf_ptr) : (pBuff + len);
    return static_cast<uint8_t>(lf - pBuff);
}

int main()
{   
    // Touch each buffer page once, to avoid page faults during the main computation
    volatile char* tBuff = static_cast<volatile char*>(buf);
    for (size_t i = 0; i < READ_BUF_CAP; i += PAGE_SIZE) {
        tBuff[i] = '\0';
    }
    volatile uint8_t* tGrid = &grid[0][0];
    for (size_t i = 0; i < MAX_GRID_SIZE * MAX_GRID_SIZE; i+= PAGE_SIZE) {
        tGrid[i] = 0;
    }
    volatile uint8_t* tNext = reinterpret_cast<volatile uint8_t*>(&next[0][0]);
    for (size_t i = 0; i < (MAX_GRID_SIZE + 1) * (MAX_GRID_SIZE + 1) * sizeof(next[0][0]); i += PAGE_SIZE) {
        tNext[i] = 0;
    }
    volatile uint8_t* tPoints = reinterpret_cast<volatile uint8_t*>(&points[0]);
    for (size_t i = 0; i < MAX_POINTS * sizeof(Point); i += PAGE_SIZE) {
        tPoints[i] = 0;
    }
    
    write(STDOUT_FILENO, "READY\n", 6);
    size_t bytes_read = stdin_read_to_buffer(buf, READ_BUF_CAP);
    uint8_t grid_side_length = find_first_lf(buf, bytes_read);
    size_t points_count = 0; // Track the number of points added

    // Read the file and convert into 2D array of 1s and 0s representing '#' and '.' respectively
    for (uint8_t x = 0; x < grid_side_length; ++x) {
        size_t i = x * (grid_side_length + 1);
        for (uint8_t y = 0; y < grid_side_length; ++y) {
            i = x * (grid_side_length + 1) + y;
            char cell = buf[i];
            // Remove the branching, always write the point coordinates. It's faster than
            // the unpredictable branching. Gotta love them long CPU pipelines
            points[points_count] = {x, y};
            points_count+= (cell == '#');
            grid[x][y] = (cell == '#');
            next[x][y] = points_count;
        }
    }
    
    for (uint8_t i = 0; i < grid_side_length; ++i) {
        next[grid_side_length][i] = points_count; // Initialize bottom row
        next[i][grid_side_length] = next[i + 1][0]; // Initialize rightmost column based on the next row's first element
    }
    int part2_found = 0;
    int part1_found = 0;

    // Idea: Iterate "pairs of points" and check if they form the edge of a square
    // Only test for possible "bottom edge of a square", so x1 <= x2 and y1 < y2
    // p3 and p4 "above" and "to the right" of p1 and p2
    for (size_t i = next[0][grid_side_length - 1]; i < points_count; ++i) {
        Point p1 = points[i];
        // Process "same row" points for part1 and part2
        uint8_t max_y = std::min(p1.y + p1.x, grid_side_length - 1);
        for (int j = next[p1.x][p1.y] ; j < next[p1.x][max_y]; ++j) {
            Point p2 = points[j];
            int16_t dy = p2.y - p1.y;
            Point p3 = {static_cast<int16_t>(p2.x - dy), static_cast<int16_t>(p2.y)};
            Point p4 = {static_cast<int16_t>(p1.x - dy), static_cast<int16_t>(p1.y)};
            part1_found += grid[p3.x][p3.y] & grid[p4.x][p4.y];
            part2_found += grid[p3.x][p3.y] & grid[p4.x][p4.y];
        }

        // Continue with lower rows for part2 only
        // For each row, find the eligible quadrant (to the right and to the bottom) 
        // to search for p2 without going out of bounds
        int max_r = std::min(static_cast<int>(grid_side_length), static_cast<int>(p1.x + grid_side_length - 1 - p1.y));
        for (int r = p1.x + 1; r < max_r; ++r) {
            int16_t dx = r - p1.x;
            uint8_t max_y = std::min(p1.y + p1.x, grid_side_length - 1 - dx);
            // if (dx > grid_side_length - 2 - p1.y) {
            //     break; 
            // }
            for (int j = next[r][p1.y] ; j < next[r][max_y]; ++j) {
                Point p2 = points[j];
                int16_t dy = p2.y - p1.y;
                Point p3 = {static_cast<int16_t>(p2.x - dy), static_cast<int16_t>(p2.y + dx)};
                Point p4 = {static_cast<int16_t>(p1.x - dy), static_cast<int16_t>(p1.y + dx)};
                part2_found += grid[p3.x][p3.y] & grid[p4.x][p4.y];
            }
        }


    }

    int output_length = snprintf(output, sizeof(output), "%d\n%d\n", part1_found, part2_found);
    if (output_length > 0) {
        write(STDOUT_FILENO, output, static_cast<size_t>(output_length));
    } else {
        write(STDOUT_FILENO, "ERROR\n", 6);
    }
    _exit(0);
}
