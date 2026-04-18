#EJERCICIO 3


opcion = ''

operador = input('Ingrese nombre del operador: ')
#IMPORTANTE: que sean solo letras y valide espacions
while not operador.isalpha() or operador.strip() == '': 
    print('Error: ingrese un nombre valido (solo letras).')
    operador = input('Ingrese nombre del operador: ')

# DIAS PARA TURNOS
lunes1 = ''
lunes2 = ''
lunes3 = ''
lunes4 = ''
martes1 = ''
martes2 = ''
martes3 = ''

while opcion != '5':
    print('\n--- MENU DE TURNOS ---')
    print('1. Reservar turno')
    print('2. Cancelar turno')
    print('3. Ver agenda del dia')
    print('4. Ver resumen general')
    print('5. Cerrar sistema')
    
    opcion = input('Seleccione una opcion: ')
    

    if opcion == '1':
        dia = input('Elija dia (1=Lunes, 2=Martes): ')
        while dia != '1' and dia != '2':
            dia = input('Error. Elija dia (1=Lunes, 2=Martes): ')
        
        paciente = input('Nombre del paciente: ')
        while not paciente.isalpha() or paciente.strip() == '':
            paciente = input('Error. Nombre del paciente: ')

    #VALIDACION PACIENTE TURNO DIA
        ya_existe = False
        if dia == '1':
            if paciente == lunes1 or paciente == lunes2 or paciente == lunes3 or paciente == lunes4:
                ya_existe = True
            
            if ya_existe:
                print('Error: El paciente ya tiene turno este dia.')
            elif lunes1 == '': lunes1 = paciente #PARA VER SI EL DIA ESTA VACIO
            elif lunes2 == '': lunes2 = paciente
            elif lunes3 == '': lunes3 = paciente
            elif lunes4 == '': lunes4 = paciente
            else: print('No hay mas cupos para el Lunes.')
        
        else: # Martes
            if paciente == martes1 or paciente == martes2 or paciente == martes3:
                ya_existe = True
            
            if ya_existe:
                print('Error: El paciente ya tiene turno este dia.')
            elif martes1 == '': martes1 = paciente
            elif martes2 == '': martes2 = paciente
            elif martes3 == '': martes3 = paciente
            else: print('No hay mas cupos para el Martes.')

    elif opcion == '2':
        dia = input('Elija dia (1=Lunes, 2=Martes): ')
        paciente = input('Nombre del paciente a cancelar: ')
        
        if dia == '1':
            if lunes1 == paciente: lunes1 = ''
            elif lunes2 == paciente: lunes2 = ''
            elif lunes3 == paciente: lunes3 = ''
            elif lunes4 == paciente: lunes4 = ''
            else: print('Paciente no encontrado.')
        elif dia == '2':
            if martes1 == paciente: martes1 = ''
            elif martes2 == paciente: martes2 = ''
            elif martes3 == paciente: martes3 = ''
            else: print('Paciente no encontrado.')

    elif opcion == '3':
        dia = input('Ver agenda (1=Lunes, 2=Martes): ')
        if dia == '1':
            print('Turno 1:', lunes1 if lunes1 != '' else '(libre)')
            print('Turno 2:', lunes2 if lunes2 != '' else '(libre)')
            print('Turno 3:', lunes3 if lunes3 != '' else '(libre)')
            print('Turno 4:', lunes4 if lunes4 != '' else '(libre)')
        elif dia == '2':
            print('Turno 1:', martes1 if martes1 != '' else '(libre)')
            print('Turno 2:', martes2 if martes2 != '' else '(libre)')
            print('Turno 3:', martes3 if martes3 != '' else '(libre)')

    elif opcion == '4':
        # CONTADOR DE OCUPADOS REPASAR!
        ocupado_l = 0
        if lunes1 != '': ocupado_l += 1
        if lunes2 != '': ocupado_l += 1
        if lunes3 != '': ocupado_l += 1
        if lunes4 != '': ocupado_l += 1
        
        ocupado_m = 0
        if martes1 != '': ocupado_m += 1
        if martes2 != '': ocupado_m += 1
        if martes3 != '': ocupado_m += 1
        
        print(f'Lunes: {ocupado_l} ocupados, {4 - ocupado_l} disponibles')
        print(f'Martes: {ocupado_m} ocupados, {3 - ocupado_m} disponibles')
        
        if ocupado_l > ocupado_m: print('Dia con mas turnos: Lunes')
        elif ocupado_m > ocupado_l: print('Dia con mas turnos: Martes')
        else: print('Empate en turnos ocupados')

    elif opcion == '5':
        print(f'Cerrando sistema. Operador: {operador}')
    else:
        print('Opcion fuera de rango.')




