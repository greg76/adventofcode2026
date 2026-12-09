// https://adventofcode.com/2026/day/9

package main

import (
	"fmt"
	"log"
	"os"
	"slices"
	"strings"
)

// Keys list the two directions in alphabetical order.
var traces = map[string]byte{"RT": 'L', "BT": '|', "LT": 'J', "LR": '-', "BL": '7', "BR": 'F'}

// Each rule gives a direction, its offset, and the tiles that connect back.
var neighbourRules = [...]struct {
	direction       byte
	dx, dy          int
	connectingTiles string
}{
	{'T', 0, -1, "|F7"},
	{'R', 1, 0, "-J7"},
	{'B', 0, 1, "|LJ"},
	{'L', -1, 0, "-FL"},
}

var basePrintTimeUS = map[byte]int64{'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}

const columnWeight = 1000

func resolve(mapStr string) [][]byte {
	var elfmap [][]byte
	for line := range strings.Lines(strings.TrimSpace(mapStr)) {
		elfmap = append(elfmap, []byte(strings.TrimRight(line, "\r\n")))
	}

	for changed := true; changed; {
		changed = false
		for y, row := range elfmap {
			for x, tile := range row {
				if tile != '.' {
					continue
				}

				var required, unknown []byte
				for _, rule := range neighbourRules {
					nx, ny := x+rule.dx, y+rule.dy
					if ny < 0 || ny >= len(elfmap) || nx < 0 || nx >= len(elfmap[ny]) {
						continue
					}
					neighbour := elfmap[ny][nx]
					if neighbour == '.' {
						unknown = append(unknown, rule.direction)
					} else if strings.IndexByte(rule.connectingTiles, neighbour) >= 0 {
						required = append(required, rule.direction)
					}
				}

				connections := required
				if len(required) != 2 {
					if len(required)+len(unknown) != 2 {
						continue
					}
					connections = append(required, unknown...)
				}
				slices.Sort(connections)
				row[x] = traces[string(connections)]
				changed = true
			}
		}
	}
	return elfmap
}

func printDuration(elfmap [][]byte) int64 {
	var total int64
	for y, row := range elfmap {
		for x, tile := range row {
			positionFactor := 1 + int64(y) + columnWeight*int64(x)
			total += basePrintTimeUS[tile] * positionFactor
		}
	}
	return total
}

func main() {
	input, err := os.ReadFile("day09.txt")
	if err != nil {
		log.Fatal(err)
	}
	fixed := resolve(string(input))
	fmt.Printf("Print duration: %d microseconds\n", printDuration(fixed))
}
