public class programa_02 {
    public static void main(String[] args) {
        int stock = 5;
        int limite = 10;
        System.out.println("=== VERIFICACIÓN DE STOCK ===");
        if (stock<limite) {
                    System.out.println("Stock bajo, iniciando reabastecimiento...");
                    while (stock<limite) {
                                    System.out.println("Agregando producto...");
                                    stock = stock+1;
                                    System.out.println(stock);
                                }
                } else {
                    System.out.println("El stock está completo");
                }
        System.out.println("=== FIN DE INVENTARIO ===");
    }
}