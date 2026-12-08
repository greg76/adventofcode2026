// https://adventofcode.com/2026/day/8

package main

import (
	"fmt"
	"log"
	"slices"
)

func generatePassword(seed string, start, length int) string {
	startIndex := start - 1
	endIndex := startIndex + length
	password := []rune(seed)
	for n := 0; len(password) < endIndex; n++ {
		blockEnd := min(2*n+1, len(password))
		for _, letter := range slices.Backward(password[n:blockEnd]) {
			password = append(password, letter)
		}
	}

	return string(password[startIndex:endIndex])
}

func main() {
	testPwd := generatePassword("abcde", 60, 8)
	fmt.Printf("test_pwd = %q\n", testPwd)
	if testPwd != "dceacbed" {
		log.Fatalf("example password = %q, want %q", testPwd, "dceacbed")
	}

	pwd := generatePassword("krdhjtcf", 1589, 16)
	fmt.Printf("pwd = %q\n", pwd)
	if pwd != "dctjhkfcdrjhdctj" {
		log.Fatalf("password = %q, want %q", pwd, "dctjhkfcdrjhdctj")
	}
}
