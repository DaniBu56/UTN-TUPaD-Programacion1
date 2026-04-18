
# Ejercicio 5 

#Nombre

print('--- BIENVENIDO A LA ARENA ---')

nombre = input('Nombre del Gladiador: ')
while not nombre.isalpha() or nombre.strip() == '':
    print('Error: Solo se permiten letras')
    nombre = input('Nombre del Gladiador: ')
print(f'Nombre del gladiador: {nombre}')

# Variables fijas
vida_jugador = 100
vida_enemigo = 100
pociones = 3
ataque_pesado = 15
ataque_enemigo = 12
turno_gladiador = True

print('=== INICIO DEL COMBATE ===')


while vida_jugador > 0 and vida_enemigo > 0:
    
    if turno_gladiador == True:
        print(f'{nombre} (HP: {vida_jugador}) vs Enemigo (HP: {vida_enemigo}) | Pociones: {pociones}')
        print('1. Ataque Pesado')
        print('2. Rafaga Veloz')
        print('3. Curar')
        
        opcion = input('Elige accion: ')
        
        while not opcion.isdigit() or (opcion != '1' and opcion != '2' and opcion != '3'):
            print('Error: Ingrese un numero valido (1, 2 o 3).')
            opcion = input('Opción: ')
            
        if opcion == '1':
            daño_final = float(ataque_pesado)
            
            if vida_enemigo < 20:
                daño_final = daño_final * 1.5
                print('Realizaste un golpe critico')
            
            vida_enemigo = vida_enemigo - int(daño_final)
            print(f'¡Atacaste al enemigo por {daño_final} puntos de daño!')
            
        elif opcion == '2':
            print('>> ¡Inicias una rafaga de golpes!')
            # 3 veces
            for i in range(3):
                vida_enemigo -= 5
                print('> Golpe conectado por 5 de daño')
                
        elif opcion == '3':
            if pociones > 0:
                vida_jugador += 30
                if vida_jugador > 100:
                    vida_jugador = 100
                pociones = pociones - 1
                print(f'Curaste 30 puntos, tu vida actual es de: {vida_jugador}')
            else:
                print('No quedan pociones y pierdes el turno')

        turno_gladiador = False
        
    else:
       
        if vida_enemigo > 0:
            vida_jugador = vida_jugador - ataque_enemigo
            print(f'El enemigo contrataca por {ataque_enemigo} puntos!')
        
        turno_gladiador = True

if vida_jugador > 0:
    print(f'¡VICTORIA! {nombre} ha ganado la batalla.')
else:
    print('DERROTA. Has caido en combate.')


    