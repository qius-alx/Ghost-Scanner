#!/usr/bin/env python3
"""
Ghost Scanner v1.0 - Advanced Nmap Automation Tool
Powered by SyntaxLab

Herramienta profesional para pentesting y auditorías de seguridad autorizadas.
Implementa 5 combinaciones poderosas de Nmap para diferentes escenarios.

Autor: [TuNombre]
GitHub: [TuUsuario]/ghost-scanner
Licencia: MIT

ADVERTENCIA: Uso exclusivo en entornos autorizados. El uso indebido es ilegal.
"""

import subprocess
import sys
import os
import ipaddress
import platform
import argparse
import threading
import time
from datetime import datetime
from pathlib import Path

# Colores para output en terminal
class Colors:
    RED = '\033[91m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    PURPLE = '\033[95m'
    CYAN = '\033[96m'
    WHITE = '\033[97m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'
    END = '\033[0m'

def print_banner():
    """Muestra el banner con el logo de SyntaxLab y el autor."""
    banner = (
        f"{Colors.CYAN}{Colors.BOLD}"
        "    .   ____                    _                    _               _     \n"
        "     / ___|   _   _   _ __   | |_    __ _  __  __ | |       __ _  | |__  \n"
        "     \\___ \\  | | | | | '_ \\  | __|  / _` | \\ \\/ / | |      / _` | | '_ \\ \n"
        "      ___) | | |_| | | | | | | |_  | (_| |  >  <  | |___  | (_| | | |_) |\n"
        "     |____/   \\__, | |_| |_|  \\__|  \\__,_| /_/\\_/ |_____|  \\__,_| |_.__/ \n"
        "              |___/                                                      \n"
        f"{Colors.PURPLE}"
        "+----------------------------------------------------+\n"
        "|       Ghost Scanner v1.0 - Powered by SyntaxLab     |\n"
        "|       TikTok: SyntaxLab                             |\n"
        "|       GitHub: qius-alx/ghost-scanner                |\n"
        "|       Para Pentesting Profesional y Laboratorios    |\n"
        "|       Uso exclusivo en entornos autorizados         |\n"
        "+----------------------------------------------------+\n"
        f"{Colors.BOLD}═══════════[ S Y N T A X L A B ]═══════════={Colors.END}"
    )
    print(banner)
    print(f"{Colors.RED}{Colors.BOLD}¡ADVERTENCIA!{Colors.END} Usa esta herramienta SOLO con permiso explícito.")
    print(f"{Colors.YELLOW}El uso indebido es ilegal y responsabilidad del usuario.{Colors.END}\n")

def check_nmap_installation():
    """Verifica si Nmap está instalado en el sistema."""
    try:
        subprocess.run(["nmap", "--version"], capture_output=True, check=True)
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        return False

def validate_network(network):
    """Valida que la entrada sea una red o host válido."""
    try:
        ipaddress.ip_network(network, strict=False)
        return True
    except ValueError:
        try:
            ipaddress.ip_address(network)
            return True
        except ValueError:
            return False

def create_output_directory():
    """Crea directorio de salida si no existe."""
    output_dir = Path("ghost_scanner_results")
    output_dir.mkdir(exist_ok=True)
    return output_dir

def show_progress():
    """Muestra un indicador de progreso mientras se ejecuta el escaneo."""
    chars = "|/-\\"
    idx = 0
    while not progress_done:
        print(f"\r{Colors.YELLOW}Escaneando... {chars[idx % len(chars)]}{Colors.END}", end="", flush=True)
        idx += 1
        time.sleep(0.1)

def run_nmap_command(command, output_name, description):
    """Ejecuta un comando Nmap y guarda los resultados."""
    global progress_done
    progress_done = False
    
    print(f"\n{Colors.BLUE}{Colors.BOLD}[INICIANDO]{Colors.END} {description}")
    print(f"{Colors.CYAN}Comando:{Colors.END} {command}")
    
    # Iniciar indicador de progreso
    progress_thread = threading.Thread(target=show_progress)
    progress_thread.daemon = True
    progress_thread.start()
    
    try:
        if platform.system() == "Windows":
            result = subprocess.run(command, shell=True, check=True, text=True, 
                                  capture_output=True, timeout=3600)  # 1 hora timeout
        else:
            result = subprocess.run(command, shell=True, check=True, 
                                  capture_output=True, text=True, timeout=3600)
        
        progress_done = True
        progress_thread.join(timeout=1)
        
        print(f"\r{Colors.GREEN}{Colors.BOLD}[COMPLETADO]{Colors.END} Escaneo finalizado exitosamente")
        print(f"{Colors.GREEN}Resultados guardados en:{Colors.END} {output_name}.[nmap|gnmap|xml]")
        
        # Mostrar resumen básico si hay salida
        if result.stdout:
            lines = result.stdout.split('\n')
            for line in lines[-10:]:  # Últimas 10 líneas
                if 'open' in line.lower() and 'port' in line.lower():
                    print(f"{Colors.YELLOW}→{Colors.END} {line}")
                    
    except subprocess.TimeoutExpired:
        progress_done = True
        print(f"\r{Colors.RED}{Colors.BOLD}[TIMEOUT]{Colors.END} El escaneo excedió el tiempo límite de 1 hora")
    except subprocess.CalledProcessError as e:
        progress_done = True
        print(f"\r{Colors.RED}{Colors.BOLD}[ERROR]{Colors.END} Error al ejecutar Nmap: {e}")
        if e.stderr:
            print(f"{Colors.RED}Detalles del error:{Colors.END} {e.stderr}")

def ghost_scanner(target, output_dir):
    """Opción 1: Ghost Scanner - Máxima Evasión"""
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    output_name = output_dir / f"ghost_scan_{timestamp}"
    
    description = "Ghost Scanner - Escaneo sigiloso con máxima evasión"
    
    cmd = (f"nmap -sS -sU -f -ff -D RND:10 -S 192.168.1.200 --source-port 53 "
           f"--data-length 25 --max-scan-delay 5s -T1 --randomize-hosts --spoof-mac 0 "
           f"-p 21,22,23,25,53,80,110,111,135,139,143,443,993,995,1723,3306,3389,5900,8080 "
           f"-oA {output_name} {target}")
    
    print(f"{Colors.PURPLE}📡 Características:{Colors.END}")
    print(f"   • Fragmentación doble para evadir firewalls")
    print(f"   • 10 IPs decoy para ocultar origen real")
    print(f"   • Spoofing de IP y MAC address")
    print(f"   • Timing ultra-lento (T1) para máximo sigilo")
    print(f"   • Escaneo TCP SYN + UDP en puertos críticos")
    print(f"   {Colors.YELLOW}⚠️  Tiempo estimado: 2-8 horas{Colors.END}")
    
    run_nmap_command(cmd, output_name, description)

def lightning_recon(target, output_dir):
    """Opción 2: Lightning Recon - Reconocimiento Rápido"""
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    output_name = output_dir / f"lightning_recon_{timestamp}"
    
    description = "Lightning Recon - Reconocimiento rápido y completo"
    
    cmd = (f"nmap -sS -sV -O -sC --script 'default,discovery,safe,version' -A "
           f"--top-ports 3000 --open --reason -T4 --min-parallelism 100 "
           f"--max-parallelism 256 --min-hostgroup 50 --max-hostgroup 100 "
           f"-oA {output_name} {target}")
    
    print(f"{Colors.PURPLE}⚡ Características:{Colors.END}")
    print(f"   • Escaneo de los 3000 puertos más comunes")
    print(f"   • Detección de servicios y OS fingerprinting")
    print(f"   • Scripts NSE para información detallada")
    print(f"   • Paralelismo optimizado para máxima velocidad")
    print(f"   • Solo muestra puertos abiertos")
    print(f"   {Colors.GREEN}⏱️  Tiempo estimado: 10-30 minutos{Colors.END}")
    
    run_nmap_command(cmd, output_name, description)

def deep_diver(target, output_dir):
    """Opción 3: Deep Diver - Análisis Exhaustivo"""
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    output_name = output_dir / f"deep_dive_{timestamp}"
    
    description = "Deep Diver - Análisis exhaustivo de host"
    
    cmd = (f"nmap -sS -sT -sU -sV -O -A -sC --script 'default,safe,discovery,version,vuln' "
           f"-p- --version-intensity 9 --osscan-guess --max-os-tries 3 --script-timeout 60s "
           f"--host-timeout 30m -T3 -oA {output_name} {target}")
    
    print(f"{Colors.PURPLE}🔍 Características:{Colors.END}")
    print(f"   • Escaneo completo de los 65,535 puertos TCP")
    print(f"   • Triple técnica: SYN + Connect + UDP")
    print(f"   • Detección intensiva de versiones (nivel 9)")
    print(f"   • Scripts de vulnerabilidades incluidos")
    print(f"   • OS detection con múltiples intentos")
    print(f"   {Colors.YELLOW}⚠️  Tiempo estimado: 1-4 horas por host{Colors.END}")
    
    run_nmap_command(cmd, output_name, description)

def firewall_mapper(target, output_dir):
    """Opción 4: Firewall Mapper - Bypass de Firewalls"""
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    output_name = output_dir / f"firewall_map_{timestamp}"
    
    description = "Firewall Mapper - Técnicas de bypass"
    
    cmd = (f"nmap -sA -sF -sX -sN --scanflags SYNACK -f --mtu 24 -D RND:8 "
           f"--source-port 80,443,53,25 --data-length 16 --defeat-rst-ratelimit "
           f"--defeat-icmp-ratelimit --packet-trace -p 1-1000 --randomize-hosts -T2 "
           f"-oA {output_name} {target}")
    
    print(f"{Colors.PURPLE}🛡️  Características:{Colors.END}")
    print(f"   • Múltiples técnicas de evasión (ACK, FIN, Xmas, Null)")
    print(f"   • Fragmentación extrema (MTU 24)")
    print(f"   • 8 decoys aleatorios para confusión")
    print(f"   • Rotación de puertos fuente confiables")
    print(f"   • Defeat rate limiting avanzado")
    print(f"   {Colors.YELLOW}⚠️  Tiempo estimado: 1-3 horas{Colors.END}")
    
    run_nmap_command(cmd, output_name, description)

def service_hunter(target, output_dir):
    """Opción 5: Service Hunter - Enumeración de Servicios"""
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    output_name = output_dir / f"service_hunter_{timestamp}"
    
    description = "Service Hunter - Enumeración intensiva de servicios"
    
    # Verificar si existen los diccionarios (ajustar rutas según el sistema)
    userdb_paths = [
        "/usr/share/nmap/nselib/data/usernames.lst",
        "C:\\Program Files (x86)\\Nmap\\nselib\\data\\usernames.lst",
        "./usernames.lst"
    ]
    passdb_paths = [
        "/usr/share/nmap/nselib/data/passwords.lst",
        "C:\\Program Files (x86)\\Nmap\\nselib\\data\\passwords.lst",
        "./passwords.lst"
    ]
    
    userdb = next((p for p in userdb_paths if os.path.exists(p)), None)
    passdb = next((p for p in passdb_paths if os.path.exists(p)), None)
    
    script_args = ""
    if userdb and passdb:
        script_args = f"--script-args 'userdb={userdb},passdb={passdb}'"
    
    cmd = (f"nmap -sS -sV -sC --script 'auth,brute,default,discovery,exploit,external,intrusive,malware,safe,version,vuln' "
           f"{script_args} --version-all --open "
           f"-p 21,22,23,25,53,80,110,111,135,139,143,389,443,445,993,995,1433,1521,3306,3389,5432,5900,6379,8080,8443,9200,27017 "
           f"-T4 -oA {output_name} {target}")
    
    print(f"{Colors.PURPLE}🎯 Características:{Colors.END}")
    print(f"   • TODAS las categorías de scripts NSE")
    print(f"   • Ataques de fuerza bruta automáticos")
    print(f"   • Detección de vulnerabilidades conocidas")
    print(f"   • Enumeración de servicios críticos")
    print(f"   • Detección de malware y backdoors")
    print(f"   {Colors.RED}⚠️  ALTO IMPACTO - Tiempo: 30min-2h{Colors.END}")
    
    run_nmap_command(cmd, output_name, description)

def show_scan_info():
    """Muestra información detallada sobre cada tipo de escaneo."""
    info = f"""
{Colors.BOLD}INFORMACIÓN DETALLADA DE ESCANEOS:{Colors.END}

{Colors.GREEN}1. Ghost Scanner{Colors.END} - Máxima Evasión
   • Nivel de ruido: ⭐ (Muy bajo)
   • Velocidad: Muy lento (2-8 horas)
   • Ideal para: Pentesting sigiloso, evadir IDS/IPS

{Colors.GREEN}2. Lightning Recon{Colors.END} - Reconocimiento Rápido  
   • Nivel de ruido: ⭐⭐⭐⭐⭐ (Muy alto)
   • Velocidad: Muy rápido (10-30 min)
   • Ideal para: Mapeo rápido de redes, auditorías con tiempo limitado

{Colors.GREEN}3. Deep Diver{Colors.END} - Análisis Exhaustivo
   • Nivel de ruido: ⭐⭐⭐ (Moderado)
   • Velocidad: Lento (1-4 horas/host)
   • Ideal para: Análisis profundo de hosts específicos

{Colors.GREEN}4. Firewall Mapper{Colors.END} - Bypass de Firewalls
   • Nivel de ruido: ⭐⭐ (Bajo-medio)
   • Velocidad: Moderado (1-3 horas)
   • Ideal para: Mapear reglas de firewall, encontrar bypasses

{Colors.GREEN}5. Service Hunter{Colors.END} - Enumeración de Servicios
   • Nivel de ruido: ⭐⭐⭐⭐ (Alto)
   • Velocidad: Moderado-rápido (30min-2h)
   • Ideal para: Enumeración intensiva, búsqueda de vulnerabilidades
"""
    print(info)

def main():
    global progress_done
    progress_done = True
    
    parser = argparse.ArgumentParser(
        description="Ghost Scanner v1.0 - Advanced Nmap Automation Tool",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Ejemplos de uso:
  python3 ghost_scanner.py -t 192.168.1.0/24 -s 1
  python3 ghost_scanner.py -t 10.0.0.1 -s 2 --info
  python3 ghost_scanner.py --interactive
        """
    )
    
    parser.add_argument("-t", "--target", help="Objetivo (red o host)")
    parser.add_argument("-s", "--scan", type=int, choices=[1,2,3,4,5], 
                       help="Tipo de escaneo (1-5)")
    parser.add_argument("--info", action="store_true", 
                       help="Mostrar información detallada de cada escaneo")
    parser.add_argument("--interactive", action="store_true", 
                       help="Modo interactivo")
    parser.add_argument("--version", action="version", version="Ghost Scanner v1.0")
    
    args = parser.parse_args()
    
    print_banner()
    
    # Verificar instalación de Nmap
    if not check_nmap_installation():
        print(f"{Colors.RED}{Colors.BOLD}ERROR:{Colors.END} Nmap no está instalado o no está en el PATH")
        print("Instala Nmap desde: https://nmap.org/download.html")
        sys.exit(1)
    
    # Verificar permisos
    if platform.system() != "Windows" and os.geteuid() != 0:
        print(f"{Colors.YELLOW}ADVERTENCIA:{Colors.END} Algunos escaneos requieren permisos de root en Linux.")
        print("Ejecuta con sudo si es necesario.\n")
    elif platform.system() == "Windows" and os.getuid() is None:
        print(f"{Colors.YELLOW}ADVERTENCIA:{Colors.END} En Windows, ejecuta como administrador si es necesario.\n")
    
    # Crear directorio de salida
    output_dir = create_output_directory()
    print(f"{Colors.CYAN}Directorio de salida:{Colors.END} {output_dir}\n")
    
    # Mostrar información si se solicita
    if args.info:
        show_scan_info()
    
    # Modo no interactivo
    if args.target and args.scan:
        if not validate_network(args.target):
            print(f"{Colors.RED}ERROR:{Colors.END} Red o host inválido")
            sys.exit(1)
        
        scan_functions = {
            1: ghost_scanner,
            2: lightning_recon, 
            3: deep_diver,
            4: firewall_mapper,
            5: service_hunter
        }
        
        scan_functions[args.scan](args.target, output_dir)
        return
    
    # Modo interactivo
    print("Opciones de Escaneo:")
    print(f"{Colors.GREEN}1.{Colors.END} Ghost Scanner - Escaneo sigiloso con máxima evasión")
    print(f"{Colors.GREEN}2.{Colors.END} Lightning Recon - Reconocimiento rápido y completo de redes")
    print(f"{Colors.GREEN}3.{Colors.END} Deep Diver - Análisis exhaustivo de un host individual")
    print(f"{Colors.GREEN}4.{Colors.END} Firewall Mapper - Mapeo de firewalls y técnicas de bypass")
    print(f"{Colors.GREEN}5.{Colors.END} Service Hunter - Enumeración intensiva de servicios")
    print(f"{Colors.CYAN}i.{Colors.END} Mostrar información detallada")
    
    choice = input(f"\n{Colors.BOLD}Selecciona una opción (1-5, i):{Colors.END} ").strip().lower()
    
    if choice == 'i':
        show_scan_info()
        choice = input(f"\n{Colors.BOLD}Selecciona una opción (1-5):{Colors.END} ").strip()
    
    if choice not in ["1", "2", "3", "4", "5"]:
        print(f"{Colors.RED}ERROR:{Colors.END} Opción inválida")
        sys.exit(1)
    
    target = input(f"{Colors.BOLD}Ingresa el objetivo (e.g., 192.168.1.0/24 o 192.168.1.1):{Colors.END} ").strip()
    if not validate_network(target):
        print(f"{Colors.RED}ERROR:{Colors.END} Red o host inválido")
        sys.exit(1)
    
    # Confirmación de seguridad
    print(f"\n{Colors.YELLOW}{Colors.BOLD}CONFIRMACIÓN DE SEGURIDAD:{Colors.END}")
    print(f"Objetivo: {Colors.CYAN}{target}{Colors.END}")
    print(f"Tipo de escaneo: {Colors.CYAN}{choice}{Colors.END}")
    confirm = input(f"\n{Colors.BOLD}¿Tienes autorización explícita para escanear este objetivo? (y/N):{Colors.END} ").strip().lower()
    
    if confirm != 'y':
        print(f"{Colors.RED}Escaneo cancelado por el usuario.{Colors.END}")
        sys.exit(0)
    
    scan_functions = {
        "1": ghost_scanner,
        "2": lightning_recon, 
        "3": deep_diver,
        "4": firewall_mapper,
        "5": service_hunter
    }
    
    scan_functions[choice](target, output_dir)
    
    print(f"\n{Colors.GREEN}{Colors.BOLD}🎉 ESCANEO COMPLETADO{Colors.END}")
    print(f"{Colors.CYAN}Verifica los resultados en el directorio:{Colors.END} {output_dir}")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n{Colors.YELLOW}Escaneo interrumpido por el usuario.{Colors.END}")
        sys.exit(0)
    except Exception as e:
        print(f"\n{Colors.RED}{Colors.BOLD}ERROR INESPERADO:{Colors.END} {e}")
        sys.exit(1)