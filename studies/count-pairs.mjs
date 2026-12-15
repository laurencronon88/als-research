// Run with Node.js 18+ using node studies/count-pairs.mjs
import { readFileSync } from 'node:fs'
const csv = readFileSync(new URL('./GSE115130.csv', import.meta.url), 'utf8')
function countPairs(csv) {
  const samples = new Set()
  const cases = new Map()
  const [header, ...lines] = csv.trim().split(/\r?\n/)
  if (header !== 'sample,case_id,region,source') throw Error('Unexpected columns')
  for (const line of lines) {
    const [id, key, region, url, extra] = line.split(',')
    if (extra !== undefined || !/^GSM\d+$/.test(id) || !/^\d+$/.test(key) ||
        !['spinal', 'oculomotor'].includes(region) || samples.has(id) ||
        url !== 'https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=' + id) throw Error(line)
    samples.add(id)
    if (!cases.has(key)) cases.set(key, new Set())
    cases.get(key).add(region)
  }
  const keys = [...cases.keys()]
  const inRegion = region => keys.filter(k => cases.get(k).has(region)).length
  return { samples: samples.size, cases: keys.length, spinalCases: inRegion('spinal'),
    oculomotorCases: inRegion('oculomotor'), pairedCases: keys.filter(k => cases.get(k).size === 2) }
}
console.log(countPairs(csv))
