export function parsePrice(priceText: string): number {
  return parseFloat(priceText.replace(/[^0-9.]/g, ''));
}

export function isSortedAscending(values: number[]): boolean {
  return values.every((v, i) => i === 0 || values[i - 1] <= v);
}

export function isSortedDescending(values: number[]): boolean {
  return values.every((v, i) => i === 0 || values[i - 1] >= v);
}

export function isSortedAlphabetically(values: string[], direction: 'asc' | 'desc'): boolean {
  const sorted = [...values].sort((a, b) =>
    direction === 'asc' ? a.localeCompare(b) : b.localeCompare(a),
  );
  return JSON.stringify(values) === JSON.stringify(sorted);
}
