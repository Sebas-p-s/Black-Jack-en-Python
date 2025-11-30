# MI BLACK JACK :p
import random

menu_activador = True

menu = '''
_______________________
|                     |
|  MENU BLACK JACK    |
|_____________________|
|                     |
| 1. Jugar            |
| 2. Creditos         |
| 3. Salir	      |
|_____________________|
'''

creditos = '''
--------------------------------
| El programa fue hecho por:   |
|     -Sebastian Pachon-       |	
| Gracias por usar mi programa |
--------------------------------
'''


def generador_numeros_usuario():
	numero_alazar = random.randint(1, 11)
	return numero_alazar

def generador_numeros_bot():
	numero_alazar = random.randint(1, 11)
	return numero_alazar


def jugar_partida():
	valor_cartas_jugador = 0
	valor_cartas_bot = 0

	while True:
		print(f"El valor de cartas del jugador es de {valor_cartas_jugador}")
		print(f"El valor de cartas del bot es de {valor_cartas_bot}")
		print("¿Deseas pedir una carta? (Si/No)")
		
		respuesta_usuario = input().capitalize()

		if respuesta_usuario == "Si":
			valor_cartas_jugador = valor_cartas_jugador + generador_numeros_usuario()
			
			# si jugador se pasa → pierde
			if valor_cartas_jugador > 21:
				print(f"Te pasaste con {valor_cartas_jugador}. Perdiste.")
				return

			# el bot pide carta si está 3 o más por debajo del jugador
			if valor_cartas_bot <= valor_cartas_jugador - 3:
				valor_cartas_bot = valor_cartas_bot + generador_numeros_bot()

				# si el bot se pasa → pierde
				if valor_cartas_bot > 21:
					print(f"El bot se pasó con {valor_cartas_bot}. ¡Ganaste!")
					return

		else:
			# jugador se planta, ahora juega el bot hasta acercarse a 21
			while valor_cartas_bot < valor_cartas_jugador and valor_cartas_bot <= 21:
				valor_cartas_bot = valor_cartas_bot + generador_numeros_bot()

			print(f"Valor final jugador: {valor_cartas_jugador}")
			print(f"Valor final bot: {valor_cartas_bot}")

			# verificar si el bot perdió
			if valor_cartas_bot > 21:
				print("El bot se pasó de 21. ¡Ganaste!")
			else:
				# comparar quién quedó más cerca de 21
				if valor_cartas_jugador > valor_cartas_bot:
					print("¡Ganaste!")
				elif valor_cartas_bot > valor_cartas_jugador:
					print("El bot ganó.")
				else:
					print("Empate.")
			return



while menu_activador:
	print(menu)
	respuesta_usuario = int(input("Ingrese una opción valida: "))

	if respuesta_usuario == 1:
		jugar_partida()

	elif respuesta_usuario == 2:
		print(creditos)

	elif respuesta_usuario == 3:
		print("Hasta la proxima.")
		menu_activador = False

	else:
		print("Respuesta no valida.")
