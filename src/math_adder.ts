export function createAdder(): { add(a: number, b: number): number } {
  return {
    add(a: number, b: number): number {
      return a + b;
    }
  };
}

export function add(a: number, b: number): number {
  return a + b;
}