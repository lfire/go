package main

import (
	"sync"
	"testing"
)

type idGen struct {
	mu sync.Mutex
	ts int64
	seq int64
}

func (g *idGen) next() int64 {
	g.mu.Lock()
	defer g.mu.Unlock()
	g.seq++
	return g.ts*1000 + g.seq
}

func TestSnowflakeConcurrent(t *testing.T) {
	g := &idGen{ts: 100}
	const n = 200
	ids := make([]int64, n)
	var wg sync.WaitGroup
	for i := 0; i < n; i++ {
		wg.Add(1)
		go func(i int) {
			defer wg.Done()
			ids[i] = g.next()
		}(i)
	}
	wg.Wait()
	seen := make(map[int64]bool, n)
	for _, id := range ids {
		if seen[id] {
			t.Fatalf("并发发号出现重复: %d", id)
		}
		seen[id] = true
	}
}
