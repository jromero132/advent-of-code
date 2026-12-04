// Copyright (c) `copyright_year` - Jose A. Romero (jromero132)

/*
 * Advent of Code `year` - Day `day`, Task `task`.
 *
 * URL: https://adventofcode.com/`year`/day/`day`
 * Author: Jose A. Romero
 */

package main

import (
	"bufio"
	"fmt"
	"io"
	"os"
)

func main() {
	var ans int64
	reader := bufio.NewReader(os.Stdin)
	for {
		line, err := reader.ReadString('\n')
		_ = line
		if err != nil {
			if err != io.EOF {
				panic(err)
			}
			break
		}
	}
	fmt.Println(ans)
}
