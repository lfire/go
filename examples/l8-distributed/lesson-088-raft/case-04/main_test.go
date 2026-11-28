package main

import (
	"sync"
	"testing"
)

type voter struct {
	mu   sync.Mutex
	voted map[int64]bool
}

func (v *voter) vote(term int64) bool {
	v.mu.Lock()
	defer v.mu.Unlock()
	if v.voted[term] {
		return false
	}
	v.voted[term] = true
	return true
}

func TestElectionConcurrent(t *testing.T) {
	v := &voter{voted: make(map[int64]bool)}
	const n = 100
	granted := make(chan bool, n)
	var wg sync.WaitGroup
	for i := 0; i < n; i++ {
		wg.Add(1)
		go func() {
			defer wg.Done()
			granted <- v.vote(7)
		}()
	}
	wg.Wait()
	close(granted)
	count := 0
	for ok := range granted {
		if ok {
			count++
		}
	}
	if count != 1 {
		t.Fatalf("同一任期应只投出一票, got %d", count)
	}
}
