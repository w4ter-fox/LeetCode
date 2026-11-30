class Cashier {
    private price: Map<number, number>;
    private customers = 0;

    constructor(private n: number,private discount: number, products: number[], prices: number[]) {
        this.price = new Map(products.map((id, i) => [id, prices[i]]));
    }

    getBill(product: number[], amount: number[]): number {
        this.customers++;
        const bill = product.reduce((sum, id, j) => sum + this.price.get(id)! * amount[j], 0);
        if (this.customers % this.n === 0) return bill * (100 - this.discount) / 100;
        return bill;
        
    }
}

/**
 * Your Cashier object will be instantiated and called as such:
 * var obj = new Cashier(n, discount, products, prices)
 * var param_1 = obj.getBill(product,amount)
 */