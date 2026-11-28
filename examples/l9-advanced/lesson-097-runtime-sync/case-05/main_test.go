package main

import (
	"sync"
	"sync/atomic"
	"testing"
)

var sink int64

// BenchmarkLock 给 mutexprofile 制造可采样的锁竞争。
func BenchmarkLock(b *testing.B) {
	var mu sync.Mutex
	var counter int64
	b.RunParallel(func(pb *testing.PB) {
		for pb.Next() {
			mu.Lock()
			counter++
			mu.Unlock()
		}
	})
	atomic.StoreInt64(&sink, counter)
}
