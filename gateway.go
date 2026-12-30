// Gateway: validates readings from standard input.
package main

import (
	"bufio"
	"fmt"
	"os"
	"strconv"
)

func main() {
	in := bufio.NewScanner(os.Stdin)
	for in.Scan() {
		v, err := strconv.ParseFloat(in.Text(), 64)
		if err != nil || v < 0 || v > 1000 {
			fmt.Fprintln(os.Stderr, "rejected:", in.Text())
			continue
		}
		fmt.Println(v)
	}
}
