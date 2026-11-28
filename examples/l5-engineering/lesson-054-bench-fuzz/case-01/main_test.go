// concat_bench_test.go —— 单文件即可 go test -bench 运行
package concat

import (
	"strings"
	"testing"
)

// Join 是被测函数（与测试同文件，保证单文件可跑）
func Join(parts []string) string {
	return strings.Join(parts, "-")
}

// 包级 sink：写进它编译器才无法证明结果没人用；写成 _ = Join(parts) 会被 DCE 消除。
var sink string

func BenchmarkJoin(b *testing.B) {
	parts := []string{"go", "test", "bench"}
	b.ReportAllocs()
	b.ResetTimer()
	for i := 0; i < b.N; i++ {
		sink = Join(parts)
	}
}
