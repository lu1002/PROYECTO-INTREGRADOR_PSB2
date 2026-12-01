# Expresiones y lógica
x = 12
y = 4
z = 2

# Evaluaciones aritméticas
operacion1 = (x + y) * z
operacion2 = (x * y) - (x / z)

print("=== EVALUACIÓN LÓGICA Y MATEMÁTICA ===")
print(operacion1)
print(operacion2)

# Evaluaciones de condiciones compuestas
condicion1 = x > y
condicion2 = z == 2

if condicion1 and condicion2: {
    print("Ambas condiciones son verdaderas")
    resultado = operacion1 + operacion2
    print(resultado)
} else: {
    print("Alguna condición no se cumplió")
}

print("=== FINALIZADO ===")