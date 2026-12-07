// https://adventofcode.com/2026/day/6

package main

import (
	"fmt"
	"log"
	"math"
	"os"
	"strconv"
	"strings"
)

type graph map[int]map[int]struct{}

func getDistances(graph graph, fromID int) map[int]int {
	distances := map[int]int{fromID: 0}
	queue := []int{fromID}
	for len(queue) > 0 {
		node := queue[0]
		queue = queue[1:]
		for neighbour := range graph[node] {
			if _, seen := distances[neighbour]; !seen {
				distances[neighbour] = distances[node] + 1
				queue = append(queue, neighbour)
			}
		}
	}
	return distances
}

func buildGraph(graphStr string) (graph, error) {
	lights := make(graph)
	addEdge := func(fromID, toID int) {
		if lights[fromID] == nil {
			lights[fromID] = make(map[int]struct{})
		}
		lights[fromID][toID] = struct{}{}
	}

	for _, line := range strings.Split(graphStr, "\n") {
		line = strings.TrimSpace(line)
		fromStr, neighboursStr, ok := strings.Cut(line, "-")
		if !ok {
			return nil, fmt.Errorf("invalid connection line %q", line)
		}
		fromID, err := strconv.Atoi(fromStr)
		if err != nil {
			return nil, fmt.Errorf("invalid connection line %q: %w", line, err)
		}
		for _, toStr := range strings.Split(neighboursStr, ",") {
			toID, err := strconv.Atoi(toStr)
			if err != nil {
				return nil, fmt.Errorf("invalid connection line %q: %w", line, err)
			}
			addEdge(fromID, toID)
			addEdge(toID, fromID)
		}
	}
	return lights, nil
}

func findMiddle(graph graph) (int, error) {
	var corners []int
	for node, neighbours := range graph {
		if len(neighbours) == 2 {
			corners = append(corners, node)
		}
	}
	if len(corners) != 4 {
		return 0, fmt.Errorf("expected 4 corners, found %d", len(corners))
	}

	firstCorner, otherCorners := corners[0], corners[1:]
	distancesFromFirst := getDistances(graph, firstCorner)
	adjacentCorner := otherCorners[0]
	for _, corner := range otherCorners[1:] {
		if distancesFromFirst[corner] < distancesFromFirst[adjacentCorner] {
			adjacentCorner = corner
		}
	}
	distancesFromAdjacent := getDistances(graph, adjacentCorner)

	width := int(math.Sqrt(float64(len(graph))))
	// The center is width - 1 steps from each of these adjacent corners.
	distanceToMiddle := width - 1
	for node := range graph {
		if distancesFromFirst[node] == distanceToMiddle && distancesFromAdjacent[node] == distanceToMiddle {
			return node, nil
		}
	}
	return 0, fmt.Errorf("could not find the center light")
}

func main() {
	input, err := os.ReadFile("day06.txt")
	if err != nil {
		log.Fatal(err)
	}
	graph, err := buildGraph(strings.TrimSpace(string(input)))
	if err != nil {
		log.Fatal(err)
	}
	middle, err := findMiddle(graph)
	if err != nil {
		log.Fatal(err)
	}
	fmt.Printf("middle=%d\n", middle)
}
