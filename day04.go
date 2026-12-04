package main

import (
	"fmt"
	"log"
	"os"
	"strings"
)

func main() {
	input, err := os.ReadFile("day04.txt")
	if err != nil {
		log.Fatal(err)
	}

	barcodes := strings.Split(string(input), "\n")
	totalLength := 0
	for i, line := range barcodes {
		barcode := strings.TrimSpace(line)
		barcodes[i] = barcode
		totalLength += getShortestLength(barcode)
	}
	mergedLength := getShortestLength(strings.Join(barcodes, ""))

	fmt.Printf("Total instruction length for all barcodes: %d\n", totalLength)
	fmt.Printf("Instruction length for the merged barcode: %d\n", mergedLength)
}

func getShortestLength(barcode string) int {
nextPatternLength:
	for patternLength := 1; patternLength <= len(barcode); patternLength++ {
		// Positions with the same offset in each repeat must agree on a color.
		for offset := range patternLength {
			var color byte = '?'
			for i := offset; i < len(barcode); i += patternLength {
				if barcode[i] == '?' {
					continue
				}
				if color != '?' && color != barcode[i] {
					continue nextPatternLength
				}
				color = barcode[i]
			}
		}
		return patternLength
	}
	return 0
}
