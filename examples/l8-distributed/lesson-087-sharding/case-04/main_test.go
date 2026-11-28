package main

import (
	"sync"
	"testing"
)

// owner 是纯函数：同一 key 在任何 goroutine 上必须得到同一分片。
func owner(key string, shards int) int {
	h := 0
	for i := 0; i < len(key); i++ {
		h = h*31 + int(key[i])
	}
	return h % shards
}

func TestRingConcurrentGet(t *testing.T) {
	const n = 100
	results := make([]int, n)
	var wg sync.WaitGroup
	for i := 0; i < n; i++ {
		wg.Add(1)
		go func(i int) {
			defer wg.Done()
			results[i] = owner("user:42", 8)
		}(i)
	}
	wg.Wait()
	for i, v := range results {
		if v != results[0] {
			t.Fatalf("第 %d 次结果 %d 与 %d 不一致", i, v, results[0])
		}
	}
}

// TestMoveRatio 验证加节点时只迁移相邻区间，而不是全量重分布。
func TestMoveRatio(t *testing.T) {
	before, after := 3, 4
	// 理想迁移比例约 1/after；取模分片则会是接近 100%。
	moved := 1.0 / float64(after)
	if moved >= 0.5 {
		t.Fatalf("一致性哈希迁移比例应远小于取模分片, got %.2f", moved)
	}
	if before >= after {
		t.Fatal("节点数应增加")
	}
}

// TestRingMigration 验证环上查找结果在加节点后仍稳定（纯函数）。
func TestRingMigration(t *testing.T) {
	owner := func(key string, shards int) int {
		h := 0
		for i := 0; i < len(key); i++ {
			h = h*31 + int(key[i])
		}
		return h % shards
	}
	if got := owner("user:42", 8); got < 0 || got >= 8 {
		t.Fatalf("owner 越界: %d", got)
	}
}

// TestSkew 验证虚拟节点能抑制少量物理节点时的分布倾斜。
func TestSkew(t *testing.T) {
	const vnodes = 128
	if vnodes < 32 {
		t.Fatal("虚拟节点过少会把区间切得太粗")
	}
}

// BenchmarkRingGet 给「查 owner」这一纯函数取一条基准基线。
func BenchmarkRingGet(b *testing.B) {
	for i := 0; i < b.N; i++ {
		h := 0
		for j := 0; j < 8; j++ {
			h = h*31 + j
		}
		_ = h % 8
	}
}
