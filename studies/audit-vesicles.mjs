// Node 18+. Run from any directory. Optionally pass the GSE179819 family SOFT.gz path.
import {readFileSync} from 'node:fs'
import {gunzipSync} from 'node:zlib'
function audit(csv, soft = '') {
  const rows = new Map()
  for (const line of csv.trim().split(/\r?\n/).slice(1)) {
    const [id,title,group,batch,source] = line.split(',')
    if (!/^GSM\d+$/.test(id) || rows.has(id) || !source.endsWith('acc='+id)) throw Error(line)
    rows.set(id,{title,group,batch})
  }
  if (rows.size !== 60) throw Error('Expected 60 series entries')
  const seen = new Set()
  for (const block of soft.split(/^\^SAMPLE = /m).slice(1)) {
    const id = block.split(/\r?\n/)[0].trim()
    if (!rows.has(id) || seen.has(id)) throw Error('Unexpected sample '+id)
    seen.add(id)
    const row = rows.get(id)
    const group = block.match(/^!Sample_characteristics_ch1 = casegroup:\s*([^\r\n]+)/mi)?.[1].trim()
    const batch = block.match(/^!Sample_characteristics_ch1 = cartridge:\s*([^\r\n]+)/mi)?.[1].trim()
    if (!group || !batch || (row.group && row.group !== group) || (row.batch && row.batch !== batch)) throw Error('Check metadata '+id)
    Object.assign(row,{group,batch})
  }
  if (soft && seen.size !== rows.size) throw Error('Incomplete family file')
  const result = {}
  for (const [id,{title,group,batch}] of rows) {
    const tissue = title.split('_')[0]
    const data = result[tissue] ??= {missing:[],counts:{}}
    if (!group && !batch) { data.missing.push(id); continue }
    if (!['ALS','Ctrl'].includes(group) || !['1st','2nd','3rd','4th','5th'].includes(batch)) throw Error(id)
    const cell = data.counts[batch] ??= {ALS:0,Ctrl:0}
    cell[group]++
  }
  for (const data of Object.values(result)) {
    data.shared = Object.keys(data.counts).filter(k=>data.counts[k].ALS && data.counts[k].Ctrl)
  }
  return result
}
const csv = readFileSync(new URL('./GSE179819.csv',import.meta.url),'utf8')
const soft = process.argv[2] ? gunzipSync(readFileSync(process.argv[2])).toString('utf8') : ''
console.log(JSON.stringify(audit(csv,soft),null,2))
