package main

import (
	"fmt"
	"log"
	"os"
	"strings"
)

type point struct {
	x, y int
}

func main() {
	rows, err := os.ReadFile("day03.txt")
	if err != nil {
		log.Fatal(err)
	}
	gridSquares, totalSquares := countSquares(string(rows))
	fmt.Printf("grid aligned & rotated squares: (%d, %d)\n", gridSquares, totalSquares)
}

func parseRows(rows string) []point {
	var coords []point
	lines := strings.Split(strings.TrimSpace(rows), "\n")
	for y, line := range lines {
		for x, cell := range strings.TrimSpace(line) {
			if cell == '#' {
				coords = append(coords, point{x, y})
			}
		}
	}
	return coords
}

func countSquares(rows string) (gridSquares, totalSquares int) {
	treeCoords := parseRows(rows)
	trees := make(map[point]struct{}, len(treeCoords))
	for _, tree := range treeCoords {
		trees[tree] = struct{}{}
	}

	// In row order, the clockwise edge pointing right and down (or straight
	// right) identifies each square exactly once.
	for i, t1 := range treeCoords {
		for _, t2 := range treeCoords[i+1:] {
			dx := t2.x - t1.x
			if dx <= 0 {
				continue
			}
			dy := t2.y - t1.y

			// Rotate the edge 90 degrees clockwise to get the opposite corners.
			t3 := point{t2.x - dy, t2.y + dx}
			t4 := point{t1.x - dy, t1.y + dx}
			_, t3Exists := trees[t3]
			_, t4Exists := trees[t4]
			if t3Exists && t4Exists {
				totalSquares++
				if dy == 0 {
					gridSquares++
				}
			}
		}
	}
	return gridSquares, totalSquares
}
