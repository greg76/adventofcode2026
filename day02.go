package main

import (
	"fmt"
	"log"
	"os"
	"strings"
)

const waypoints = "roygbv"

func main() {
	input, err := os.ReadFile("day02.txt")
	if err != nil {
		log.Fatal(err)
	}

	program, err := parseProgram(strings.TrimSpace(string(input)))
	if err != nil {
		log.Fatal(err)
	}
	fmt.Printf("get_distance(prg)=%d\n", distance(program))
	fmt.Printf("get_distance(reorder_prg(prg))=%d\n", distance(reorder(program)))
}

func parseProgram(input string) ([]int, error) {
	program := make([]int, 0, len(input))
	for _, command := range input {
		position := strings.IndexRune(waypoints, command)
		if position < 0 {
			return nil, fmt.Errorf("unknown waypoint %q", command)
		}
		program = append(program, position)
	}
	return program, nil
}

func distance(program []int) int {
	total := 0
	previous := 0
	for _, next := range program {
		total += forwardSteps(previous, next)
		previous = next
	}
	return total
}

func reorder(program []int) []int {
	var counts [len(waypoints)]int
	for _, position := range program {
		counts[position]++
	}

	reordered := make([]int, 0, len(program))
	// Visit r first, then walk backward through the remaining waypoint indices.
	for offset := range len(waypoints) {
		position := (len(waypoints) - offset) % len(waypoints)
		for range counts[position] {
			reordered = append(reordered, position)
		}
	}
	return reordered
}

func forwardSteps(from, to int) int {
	steps := to - from
	if steps <= 0 {
		steps += len(waypoints)
	}
	return steps
}
