let valor: number | string;

function procesarValor(dato: number | string): void {
    if (typeof dato === "number") {
        console.log(dato * 2);
    } else {
        console.log(dato.toUpperCase());
    }
}

// Ejemplos
procesarValor(8);       // 16
procesarValor("hola");  // HOLA