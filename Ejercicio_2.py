#Ejercicio 2

usuario_correcto = 'alumno'
clave_correcta = 'python123'
intentos = 0
acceso = False

while intentos < 3 and acceso == False:
    intentos = intentos + 1
    print(f'Intento {intentos}/3. Intente nuevamente')
    usuario = input('Usuario: ')
    clave = input('Clave: ')
    
    if usuario == usuario_correcto and clave == clave_correcta:
        acceso = True
    else:
        print('Error intente de nuevo')

if acceso == True:
    print('Acceso concedido')
    opcion = ''
    while opcion != '4':
        print('1) Estado de inscripcion 2) Cambiar clave 3) Mensaje Motivacional 4) Salir')
        opcion = input('Opcion: ')
        
        if opcion == '1':
            print('Estado: Inscripto')
        elif opcion == '2':
            nueva_clave = input('Nueva clave: ')
            if len(nueva_clave) >= 6:
                confirmar = input('Confirme clave: ')
                if nueva_clave == confirmar:
                    clave_correcta = nueva_clave
                    print('Clave cambiada.')
                else:
                    print('Error: no coinciden.')
            else:
                print('Error: mínimo 6 caracteres.')
        elif opcion == "3":
            print('Cada dia es una nueva aventura por vivir!')
        elif opcion == "4":
            print('Cerrando sesion')
        else:
            print('Error: opcion invalida')
else:
    print('Cuenta bloqueada.')


