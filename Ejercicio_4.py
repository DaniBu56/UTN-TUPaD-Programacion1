#EJERCICIO 4


energia = 100
tiempo = 12
cerraduras = 0
alarma = False
codigo = ''

forzar_cerradura_seguidas = 0

nombre_agente = input('Nombre del agente: ')
while not nombre_agente.isalpha():
    nombre_agente = input('Error, colocar solo letras. Intente de nuevo nombre: ')

#EL JUEGO CONTINUA MIENTRAS:
while energia > 0 and tiempo > 0 and cerraduras < 3 and alarma == False:
    print(f'Energia: {energia} | Tiempo: {tiempo} | Cerraduras: {cerraduras}')
    print('1-Forzar cerradura 2-Hackear panel 3-Descansar')
    
    opcion = input('Elija opcion: ')
    
    if opcion == '1':
        forzar_cerradura_seguidas += 1
        energia -= 20
        tiempo -= 2
        
        if forzar_cerradura_seguidas == 3:
            alarma = True
            print('se activa alarma, la boveda no abre!')
        else:
            print('cerradura abierta.')
            cerraduras += 1
            
    elif opcion == '2':
        forzar_cerradura_seguidas = 0
        energia -= 10 
        tiempo -= 3
        
        for i in range(4):
            codigo += 'A'
            print('Hackeando panel')
            
        if len(codigo) >= 8:
            print('Hackeado, se abre una cerradura.')
            cerraduras += 1
            codigo = '' 
            
    elif opcion == '3':
        forzar_cerradura_seguidas = 0
        energia += 15
        if energia > 100: 
            energia = 100 #NO PUEDE SER MAYOR A 100
        tiempo -= 1
        print('Descanso')
    
    else:
        print('Opcion no valida. Elija una opcion valida')

if cerraduras == 3:
    print('VICTORIA!')
else:
    print('DERROTA')






