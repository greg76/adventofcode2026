package main

import (
	"bufio"
	"cmp"
	"fmt"
	"log"
	"maps"
	"os"
	"slices"
	"strconv"
	"strings"
)

func main() {
	numbers, err := readNumbers("day01.txt")
	if err != nil {
		log.Fatal(err)
	}

	counts := make(map[int]int)
	for _, number := range numbers {
		counts[number]++
	}

	ordered := slices.Collect(maps.Keys(counts))
	slices.SortFunc(ordered, func(a, b int) int {
		return cmp.Compare(counts[b], counts[a])
	})

	groupSize := min(3, len(ordered))
	top := ordered[:groupSize]
	bottom := ordered[len(ordered)-groupSize:]
	fmt.Printf("top=%v prod(top)=%d\n", top, product(top))
	fmt.Printf("bottom=%v prod(bottom)=%d\n", bottom, product(bottom))
}

func readNumbers(path string) ([]int, error) {
	file, err := os.Open(path)
	if err != nil {
		return nil, err
	}
	defer file.Close()

	var numbers []int
	scanner := bufio.NewScanner(file)
	for scanner.Scan() {
		number, err := strconv.Atoi(strings.TrimSpace(scanner.Text()))
		if err != nil {
			return nil, err
		}
		numbers = append(numbers, number)
	}
	return numbers, scanner.Err()
}

func product(numbers []int) int {
	result := 1
	for _, number := range numbers {
		result *= number
	}
	return result
}
