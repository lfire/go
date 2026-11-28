// 用 @vue/compiler-dom 逐个编译 Markdown 里的组件标签，一次找全模板错误。
import { compile } from '@vue/compiler-dom'
import fs from 'node:fs'
import path from 'node:path'

const docs = process.argv[2] || 'docs'
const files = []
function walk(dir) {
  for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    if (e.name === '.vitepress' || e.name === 'node_modules') continue
    const p = path.join(dir, e.name)
    if (e.isDirectory()) walk(p)
    else if (e.name.endsWith('.md')) files.push(p)
  }
}
walk(docs)

let total = 0
const bad = []
for (const f of files.sort()) {
  const lines = fs.readFileSync(f, 'utf8').split('\n')
  let buf = ''
  let start = 0
  let collecting = false
  for (let i = 0; i < lines.length; i++) {
    const l = lines[i]
    if (!collecting && /^\s*<[A-Z]/.test(l)) {
      collecting = true
      start = i + 1
      buf = l
    } else if (collecting) {
      // 保留真实换行：JSON 属性里混入真实换行是常见错误，trim 会把它掩盖掉
      buf += '\n' + l
    } else continue
    if (!/\/>\s*$|<\/[A-Z][A-Za-z]*>\s*$/.test(buf.trim())) {
      // 组件可能是多行；最多累积 12 行，避免吞掉整篇正文
      if (i - start < 12) continue
    }
    collecting = false
    if (!buf) continue
    total++
    const errs = []
    try {
      compile(buf, {
        onError(e) { errs.push(e.message) },
        onWarn() {},
      })
    } catch (e) {
      errs.push(String(e.message || e))
    }
    if (errs.length) bad.push({ file: f, line: start, msg: errs[0], src: buf.slice(0, 150) })
    buf = ''
  }
}
console.log('='.repeat(64))
console.log(`组件标签: ${total} | 模板错误: ${bad.length}`)
console.log('='.repeat(64))
for (const b of bad.slice(0, 60)) {
  console.log(`  - ${b.file}:${b.line} ${b.msg}`)
  console.log(`      ${b.src}...`)
}
if (bad.length > 60) console.log(`  ... 还有 ${bad.length - 60}`)
process.exit(bad.length ? 1 : 0)
