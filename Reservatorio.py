Nivel = float(input("Digite o nível em litros: "))
reservatorio = { 1: "0 a 8",
                 2: "9 a 20",
                 3: "21 a 40",
                 4: "41 a 100",
                 5: "101 ou mais"}
               
              

import colorama
from colorama import Fore, Style

if Nivel <= 8:
    print(Fore.RED + reservatorio[1] + " - MUITO BAIXO ESTADO CRÍTICO" + Style.RESET_ALL)
elif Nivel <= 20:
    print(Fore.YELLOW + reservatorio[2] + " - Nível baixo" + Style.RESET_ALL)
elif Nivel <= 40:
    print(Fore.GREEN + reservatorio[3] + " - Nível médio" + Style.RESET_ALL)
elif Nivel <= 100:
    print(Fore.CYAN + reservatorio[4] + " - Nível alto" + Style.RESET_ALL)
else:
    print(Fore.BLUE + reservatorio[5] + " - Nível muito alto (ALERTA)" + Style.RESET_ALL)
