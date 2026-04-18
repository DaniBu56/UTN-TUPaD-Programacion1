# Ejercicio 1

nombre_cliente = input('Ingrese nombre del cliente: ')
while not nombre_cliente.isalpha():
    print('Error, ingrese un nombre solo con letras')
    nombre_cliente = input('Ingrese nombre del cliente nuevamente: ')
    

cantidad_a_comprar = input('Ingrese cantidad de productos a comprar: ')
while not cantidad_a_comprar.isdigit() or int(cantidad_a_comprar) <= 0:
    print('Error, Ingrese cantidad de productos a comprar nuevamente mayor a 0')
    cantidad_a_comprar = input('Ingrese cantidad de productos a comprar nuevamente mayor a 0: ')
cantidad_a_comprar = int(cantidad_a_comprar)


total_bruto = 0 
detalle = ''

for i in range(cantidad_a_comprar):
    print(f'Producto {i+1}:')
    precio = input('Ingrese precio del producto en enteros: ')
    while not precio.isdigit():
        print('Error, ingrese un número válido')
        precio = input('Ingrese precio del producto nuevamente: ')
    
    total_bruto = total_bruto + int(precio)
    detalle += f'Producto {i+1} - Precio: {precio}\n'

tiene_descuento = input('\n¿La compra total tiene descuento (S/N)?: ').lower()
while tiene_descuento != 's' and tiene_descuento != 'n':
    print('Error, ingrese s/n')
    tiene_descuento = input('¿Tiene descuento (S/N)?: ').lower()

descuento_total = 0

if tiene_descuento == 's':
    descuento_total = total_bruto * 0.10
    total_final = total_bruto - descuento_total
else:
    total_final = total_bruto

promedio = total_final / cantidad_a_comprar


print(f'Cliente: {nombre_cliente}')
print(f'Cantidad de productos: {cantidad_a_comprar}')
print(f'Producto: {detalle}')
print('')
print(f'Total sin descuento: {total_bruto}')
print(f'Total con descuentos: {total_final}')
print(f'Ahorro: {descuento_total}')
print(f'promedio por producto: {promedio}')




