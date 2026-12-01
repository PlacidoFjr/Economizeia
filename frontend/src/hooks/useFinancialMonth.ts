import { useEffect, useRef, useState } from 'react'
import { isSameMonth } from 'date-fns'
import { financialMonth } from '../utils/financialPeriod'

export function useFinancialMonth(cycleDay: number) {
  const [selected, setSelected] = useState(() => financialMonth(new Date(), cycleDay))
  const current = useRef(selected)
  useEffect(() => {
    const refresh = () => {
      const next = financialMonth(new Date(), cycleDay)
      if (isSameMonth(current.current, next)) return
      const previous = current.current
      current.current = next
      setSelected(value => isSameMonth(value, previous) ? next : value)
    }
    refresh()
    const timer = window.setInterval(refresh, 60000)
    document.addEventListener('visibilitychange', refresh)
    return () => { window.clearInterval(timer); document.removeEventListener('visibilitychange', refresh) }
  }, [cycleDay])
  return [selected, setSelected] as const
}
