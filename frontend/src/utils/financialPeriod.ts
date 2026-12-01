import { addMonths, format, startOfMonth, subDays } from 'date-fns'

export function financialMonth(today: Date, day = 1) {
  const month = startOfMonth(today)
  const firstDay = Math.min(day, new Date(today.getFullYear(), today.getMonth() + 1, 0).getDate())
  return today.getDate() >= firstDay ? month : addMonths(month, -1)
}

export function financialBounds(month: Date, day = 1) {
  const start = (value: Date) => new Date(value.getFullYear(), value.getMonth(),
    Math.min(day, new Date(value.getFullYear(), value.getMonth() + 1, 0).getDate()))
  return { start: start(month), end: subDays(start(addMonths(month, 1)), 1) }
}

export function financialPeriodLabel(month: Date, day: number) {
  const { start, end } = financialBounds(month, day)
  return format(start, 'dd/MM/yyyy') + ' a ' + format(end, 'dd/MM/yyyy')
}
