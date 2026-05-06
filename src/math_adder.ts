interface Adder {
  add(a: number, b: number): number;
}

function createAdder(): Adder {
  return {
    add(a: number, b: number): number {
      return a + b;
    }
  };
}

export { createAdder, Adder };