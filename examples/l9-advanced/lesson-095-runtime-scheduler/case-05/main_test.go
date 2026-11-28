package main

import (
	"sync/atomic"
	"testing"
)

var sink int64

func busy(n int) int {
	s := 0
	for i := 0; i < n; i++ {
		s += i % 7
	}
	return s
}

// BenchmarkBusy 制造并发负载，供 go tool trace 观察 G 的调度与等待。
func BenchmarkBusy(b *testing.B) {
	b.RunParallel(func(pb *testing.PB) {
		local := 0
		for pb.Next() {
			local += busy(64)
		}
		atomic.AddInt64(&sink, int64(local))
	})
}
