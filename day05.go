// https://adventofcode.com/2026/day/5

package main

import (
	"fmt"
	"log"
	"os"
	"strconv"
	"strings"
)

const (
	presses         = 3
	maxDisplayValue = 9999
)

func applyButton(value int, button string) (int, error) {
	switch {
	case strings.HasPrefix(button, "/"):
		number, err := strconv.Atoi(button[1:])
		if err != nil {
			return 0, err
		}
		if number == 0 {
			return 0, fmt.Errorf("button %q divides by zero", button)
		}
		return value / number, nil
	case strings.HasPrefix(button, "*"):
		number, err := strconv.Atoi(button[1:])
		if err != nil {
			return 0, err
		}
		return value * number, nil
	case button == "oct":
		return strconv.Atoi(strconv.FormatInt(int64(value), 8))
	case button == "bksp":
		return value / 10, nil
	default:
		if old, replacement, ok := strings.Cut(button, "->"); ok {
			return strconv.Atoi(strings.ReplaceAll(strconv.Itoa(value), old, replacement))
		}
		number, err := strconv.Atoi(button)
		if err != nil {
			return 0, err
		}
		return value*10 + number, nil
	}
}

func getValuesForPresses(buttons []string, pressCount int) (map[int]struct{}, error) {
	values := map[int]struct{}{0: {}}
	for range pressCount {
		nextValues := make(map[int]struct{})
		for value := range values {
			for _, button := range buttons {
				result, err := applyButton(value, button)
				if err != nil {
					return nil, err
				}
				nextValues[result] = struct{}{}
			}
		}
		values = nextValues
	}
	return values, nil
}

func getAllValues(buttons []string) (map[int]struct{}, error) {
	visited := map[int]struct{}{0: {}}
	queue := []int{0}
	for len(queue) > 0 {
		current := queue[0]
		queue = queue[1:]
		for _, button := range buttons {
			result, err := applyButton(current, button)
			if err != nil {
				return nil, err
			}
			if result > maxDisplayValue {
				continue
			}
			if _, seen := visited[result]; !seen {
				visited[result] = struct{}{}
				queue = append(queue, result)
			}
		}
	}
	return visited, nil
}

func sumValues(values map[int]struct{}) int {
	total := 0
	for value := range values {
		total += value
	}
	return total
}

func main() {
	inputPath := "day05.txt"
	input, err := os.ReadFile(inputPath)
	if err != nil {
		log.Fatal(err)
	}
	buttons := strings.Fields(string(input))
	for i, button := range buttons {
		buttons[i] = strings.Trim(button, "[]")
	}
	fmt.Printf("buttons(%d): %s\n", len(buttons), strings.Join(buttons, ", "))

	values, err := getValuesForPresses(buttons, presses)
	if err != nil {
		log.Fatal(err)
	}
	total := sumValues(values)
	fmt.Printf("sum after %d presses= %d\n", presses, total)

	allValues, err := getAllValues(buttons)
	if err != nil {
		log.Fatal(err)
	}
	sumOfAllValues := sumValues(allValues)
	fmt.Printf("sum_of_all_values= %d\n", sumOfAllValues)
}
