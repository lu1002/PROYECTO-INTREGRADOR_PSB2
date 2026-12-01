public class programa_03 {
    public static void main(String[] args) {
        int x = 12;
        int y = 4;
        int z = 2;
        int operacion1 = (x+y)*z;
        int operacion2 = (x*y)-(x/z);
        System.out.println("=== EVALUACIÓN LÓGICA Y MATEMÁTICA ===");
        System.out.println(operacion1);
        System.out.println(operacion2);
        boolean condicion1 = x>y;
        boolean condicion2 = z==2;
        if (condicion1 && condicion2) {
                    System.out.println("Ambas condiciones son verdaderas");
                    int resultado = operacion1+operacion2;
                    System.out.println(resultado);
                } else {
                    System.out.println("Alguna condición no se cumplió");
                }
        System.out.println("=== FINALIZADO ===");
    }
}